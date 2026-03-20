"""
HTML Email Sender with Attachments
Uses Outlook/Hotmail SMTP with TLS
"""

import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from config import EMAIL_ADDRESS, EMAIL_PASSWORD, SMTP_HOST, SMTP_PORT


def send_email(
    to: str,
    subject: str,
    html_body: str,
    attachments: list[str] = None
):
    """
    Send an HTML email with optional file attachments.

    Args:
        to:          Recipient email address (or comma-separated list)
        subject:     Email subject line
        html_body:   HTML string for the email body
        attachments: List of file paths to attach (optional)
    """

    # ── Build message ──────────────────────────────────────────────────────────
    msg = MIMEMultipart("alternative")
    msg["From"]    = EMAIL_ADDRESS
    msg["To"]      = to
    msg["Subject"] = subject

    # Plain-text fallback (strip tags very roughly)
    import re
    plain_text = re.sub(r"<[^>]+>", "", html_body).strip()
    msg.attach(MIMEText(plain_text, "plain"))
    msg.attach(MIMEText(html_body,  "html"))

    # ── Attachments ────────────────────────────────────────────────────────────
    if attachments:
        # Switch to "mixed" so we can carry both alternative parts + files
        mixed = MIMEMultipart("mixed")
        mixed["From"]    = msg["From"]
        mixed["To"]      = msg["To"]
        mixed["Subject"] = msg["Subject"]
        mixed.attach(msg)   # nest the alternative part

        for path in attachments:
            if not os.path.isfile(path):
                print(f"  ⚠  Skipping missing file: {path}")
                continue

            with open(path, "rb") as f:
                part = MIMEBase("application", "octet-stream")
                part.set_payload(f.read())

            encoders.encode_base64(part)
            filename = os.path.basename(path)
            part.add_header(
                "Content-Disposition",
                f'attachment; filename="{filename}"',
            )
            mixed.attach(part)

        msg = mixed   # use the mixed wrapper as the final message

    # ── Send ───────────────────────────────────────────────────────────────────
    try:
        print(f"\n📧 Connecting to {SMTP_HOST}:{SMTP_PORT} …")
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=30) as server:
            server.ehlo()
            server.starttls()          # Outlook requires STARTTLS
            server.ehlo()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.sendmail(EMAIL_ADDRESS, to.split(","), msg.as_string())

        print(f"✅ Email sent successfully to {to}")

    except smtplib.SMTPAuthenticationError:
        print("❌ Authentication failed. Check your email/password in config.py.")
        print("   Tip: use an App Password if 2-FA is enabled on your account.")
        raise
    except smtplib.SMTPException as e:
        print(f"❌ SMTP error: {e}")
        raise
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        raise


# ── Quick demo ─────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    from templates import render_welcome_email

    send_email(
        to="recipient@example.com",
        subject="👋 Welcome – HTML Email Demo",
        html_body=render_welcome_email(
            recipient_name="Alice",
            message="This is a test email sent via Python and Outlook SMTP."
        ),
        attachments=["sample_attachment.txt"],   # must exist in project folder
    )
