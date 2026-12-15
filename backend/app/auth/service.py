import smtplib
from uuid import uuid4

from fastapi import HTTPException
from psycopg import Connection
from psycopg.errors import UniqueViolation

from app.auth.email import send_verification
from app.auth.schemas import AccountResponse
from app.auth.security import check_password, hash_password, hash_token, new_token
from app.config import get_settings
from app.footprints import footprint, traced


def issue(db, account_id):
    token = new_token()
    db.execute(
        """INSERT INTO verification_tokens(id,account_id,token_hash,expires_at)
                  VALUES (%s,%s,%s,now()+%s * interval '1 hour')""",
        (uuid4(), account_id, hash_token(token), get_settings().verify_hours),
    )
    return token


def deliver(email, token):
    try:
        send_verification(email, token)
    except (OSError, smtplib.SMTPException):
        raise HTTPException(503, "Email delivery unavailable; request a new link later") from None


def register(db: Connection, email: str, password: str):
    email = email.strip().lower()
    identifier, digest = uuid4(), hash_password(password)
    try:
        with db.transaction():
            db.execute(
                "INSERT INTO accounts(id,email,password_hash) VALUES (%s,%s,%s)",
                (identifier, email, digest),
            )
            token = issue(db, identifier)
    except UniqueViolation:
        raise HTTPException(409, "Email already registered") from None
    deliver(email, token)


def resend(db, email):
    email = email.strip().lower()
    with db.transaction():
        row = db.execute(
            "SELECT id FROM accounts WHERE email=%s AND verified_at IS NULL", (email,)
        ).fetchone()
        if not row:
            return
        token = issue(db, row["id"])
    deliver(email, token)


def verify(db, token):
    with db.transaction():
        row = db.execute(
            """UPDATE verification_tokens SET consumed_at=now()
            WHERE token_hash=%s AND consumed_at IS NULL AND expires_at>now()
                RETURNING account_id""",
            (hash_token(token),),
        ).fetchone()
        if (
            not row
            or not db.execute(
                """UPDATE accounts SET verified_at=now()
                   WHERE id=%s AND verified_at IS NULL""",
                (row["account_id"],),
            ).rowcount
        ):
            raise HTTPException(400, "Verification link invalid or expired")


@traced
def login(db, email, password):
    footprint("auth.login.lookup_account")
    row = db.execute("SELECT * FROM accounts WHERE email=%s", (email.strip().lower(),)).fetchone()
    if not row or not check_password(row["password_hash"], password):
        footprint("auth.login.credentials_rejected")
        raise HTTPException(401, "Invalid email or password")
    account = AccountResponse.model_validate(row)
    if not account.verified_at:
        footprint("auth.login.email_unverified")
        raise HTTPException(403, "Verify your email before signing in")
    footprint("auth.login.create_session")
    token = new_token()
    db.execute(
        """INSERT INTO login_sessions(id,account_id,token_hash,expires_at)
        VALUES (%s,%s,%s,now()+%s * interval '1 hour')""",
        (uuid4(), account.id, hash_token(token), get_settings().session_hours),
    )
    return account, token


@traced
def account_for_session(db, token):
    if not token:
        raise HTTPException(401, "Authentication required")
    row = db.execute(
        """SELECT a.id,a.email,a.role,a.verified_at FROM accounts a
        JOIN login_sessions s ON s.account_id=a.id WHERE s.token_hash=%s
        AND s.revoked_at IS NULL AND s.expires_at>now() AND a.verified_at IS NOT NULL""",
        (hash_token(token),),
    ).fetchone()
    if not row:
        footprint("auth.session.invalid_or_expired")
        raise HTTPException(401, "Session expired or invalid")
    return AccountResponse.model_validate(row)


@traced
def logout(db, token):
    if token:
        db.execute(
            "UPDATE login_sessions SET revoked_at=now() WHERE token_hash=%s AND revoked_at IS NULL",
            (hash_token(token),),
        )
