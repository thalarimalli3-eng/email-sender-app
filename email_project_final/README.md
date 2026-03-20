# 📧 Python HTML Email Sender (Outlook / Hotmail)

Send beautiful HTML emails with file attachments using Python and Outlook SMTP.

---

## 📁 Project Structure

```
email_project/
├── email_sender.py       # Core send function + demo entry point
├── templates.py          # Reusable HTML email templates
├── config.py             # ⚠️  Your credentials (keep private!)
├── sample_attachment.txt # Example attachment
└── README.md
```

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install secure-smtplib   # optional; stdlib smtplib is used by default
```
> No third-party packages are required — everything uses Python's standard library.

### 2. Set your credentials
Open **config.py** and fill in your Outlook email and password:
```python
EMAIL_ADDRESS = "your_email@outlook.com"
EMAIL_PASSWORD = "your_password_here"
```

> **Using 2-Factor Authentication?**
> Go to [account.microsoft.com](https://account.microsoft.com) → Security → App passwords
> and generate an App Password to use here instead of your real password.

### 3. Run the demo
```bash
python email_sender.py
```

---

## 🛠 Usage in Your Code

```python
from email_sender import send_email
from templates import render_welcome_email, render_notification_email

# ── Welcome / general email ───────────────────────────────────
send_email(
    to="alice@example.com",
    subject="Welcome aboard!",
    html_body=render_welcome_email(
        recipient_name="Alice",
        message="Thanks for signing up. We're excited to have you!"
    ),
    attachments=["invoice.pdf", "guide.docx"]   # optional
)

# ── Notification email ────────────────────────────────────────
send_email(
    to="bob@example.com",
    subject="Your order has shipped 🚚",
    html_body=render_notification_email(
        title="Order #1042 Shipped",
        body_html="<p>Your package is on its way and will arrive by <strong>Friday</strong>.</p>",
        cta_text="Track Order",
        cta_url="https://tracking.example.com/1042"
    )
)
```

---

## 📬 SMTP Settings (Outlook)

| Setting   | Value                      |
|-----------|----------------------------|
| Host      | smtp-mail.outlook.com      |
| Port      | 587                        |
| Security  | STARTTLS                   |

---

## ⚠️ Security Tips

- **Never** commit `config.py` to Git. Add it to `.gitignore`.
- For production, load credentials from environment variables:
  ```python
  import os
  EMAIL_ADDRESS = os.environ["EMAIL_ADDRESS"]
  EMAIL_PASSWORD = os.environ["EMAIL_PASSWORD"]
  ```

---

## 🧩 Adding Custom Templates

Add a new function to `templates.py`:

```python
def render_invoice_email(customer: str, amount: str) -> str:
    return f"""
    <html><body>
      <h1>Invoice for {customer}</h1>
      <p>Amount due: <strong>{amount}</strong></p>
    </body></html>
    """
```

Then use it in `email_sender.py` just like the existing templates.
