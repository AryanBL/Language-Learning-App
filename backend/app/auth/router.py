from collections import defaultdict, deque
from datetime import UTC, datetime, timedelta
from threading import Lock

from fastapi import APIRouter, Cookie, Depends, HTTPException, Request, Response, status
from psycopg import Connection

from app.auth import service
from app.auth.schemas import (
    AccountResponse,
    LoginRequest,
    MessageResponse,
    RegisterRequest,
    ResendRequest,
    VerifyRequest,
)
from app.auth.schemas import AccountResponse as Account
from app.config import get_settings
from app.db import get_db, get_pool
from app.footprints import footprint, traced

router = APIRouter(prefix="/api/auth", tags=["auth"])
_attempts: dict[str, deque[datetime]] = defaultdict(deque)
_lock = Lock()


@traced
def throttle(request: Request) -> None:
    # Local development protection. A shared limiter is required for multiple workers.
    key = f"{request.client.host if request.client else 'unknown'}:{request.url.path}"
    cutoff = datetime.now(UTC) - timedelta(minutes=15)
    with _lock:
        attempts = _attempts[key]
        while attempts and attempts[0] < cutoff:
            attempts.popleft()
        if len(attempts) >= 10:
            footprint("auth.throttle.rate_limited")
            raise HTTPException(status.HTTP_429_TOO_MANY_REQUESTS, "Too many requests; try later")
        attempts.append(datetime.now(UTC))


@traced
def current_account(session: str | None = Cookie(default=None)) -> Account:
    if not session:
        footprint("auth.session.cookie_missing")
        raise HTTPException(401, "Authentication required")
    footprint("auth.session.acquire_database")
    with get_pool().connection() as db:
        return service.account_for_session(db, session)


@traced
def learner(account: Account = Depends(current_account)) -> Account:
    if account.role != "learner":
        footprint("auth.learner.role_rejected")
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Learner access required")
    return account


@router.post(
    "/register", response_model=MessageResponse, status_code=201, dependencies=[Depends(throttle)]
)
def register(body: RegisterRequest, db: Connection = Depends(get_db)) -> MessageResponse:
    service.register(db, str(body.email), body.password)
    return MessageResponse(message="Check your email for a verification link")


@router.post("/resend", response_model=MessageResponse, dependencies=[Depends(throttle)])
def resend(body: ResendRequest, db: Connection = Depends(get_db)) -> MessageResponse:
    service.resend(db, str(body.email))
    return MessageResponse(message="If an unverified account exists, a link has been sent")


@router.post("/verify", response_model=MessageResponse, dependencies=[Depends(throttle)])
def verify(body: VerifyRequest, db: Connection = Depends(get_db)) -> MessageResponse:
    service.verify(db, body.token)
    return MessageResponse(message="Email verified. You can now sign in")


@router.post("/login", response_model=AccountResponse, dependencies=[Depends(throttle)])
@traced
def login(body: LoginRequest, response: Response, db: Connection = Depends(get_db)) -> Account:
    account, token = service.login(db, str(body.email), body.password)
    settings = get_settings()
    footprint("auth.login.set_session_cookie")
    response.set_cookie(
        "session",
        token,
        max_age=settings.session_hours * 3600,
        httponly=True,
        secure=settings.cookie_secure,
        samesite="lax",
        path="/",
    )
    return account


@router.post("/logout", response_model=MessageResponse)
@traced
def logout(
    response: Response, session: str | None = Cookie(default=None), db: Connection = Depends(get_db)
) -> MessageResponse:
    service.logout(db, session)
    response.delete_cookie(
        "session", path="/", secure=get_settings().cookie_secure, httponly=True, samesite="lax"
    )
    return MessageResponse(message="Signed out")


@router.get("/me", response_model=AccountResponse)
def me(account: Account = Depends(current_account)) -> Account:
    return account


@router.get("/learner", response_model=MessageResponse)
def learner_home(_: Account = Depends(learner)) -> MessageResponse:
    return MessageResponse(message="Learner access granted")
