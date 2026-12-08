import smtplib
from email.message import EmailMessage
from urllib.parse import quote

from app.config import get_settings


def send_verification(email: str, token: str) -> None:
    settings = get_settings()
    message = EmailMessage()
    message["From"] = settings.email_from
    message["To"] = email
    message["Subject"] = "Verify your language learning account"
    # Fragment data is not sent in HTTP requests to the frontend server.
    url = f"{settings.frontend_origin}/verify#token={quote(token)}"
    message.set_content(
        f"Open this link within {settings.verify_hours} hours to verify your email:\n{url}\n"
    )
    with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=10) as smtp:
        smtp.send_message(message)
