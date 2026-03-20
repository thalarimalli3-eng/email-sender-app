"""
templates.py – Reusable HTML email templates
"""


def render_welcome_email(recipient_name: str, message: str) -> str:
    """A clean, responsive welcome / general-purpose HTML email."""
    return f"""
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Email</title>
</head>
<body style="margin:0;padding:0;background-color:#f4f6f9;font-family:Arial,Helvetica,sans-serif;">

  <!-- Wrapper -->
  <table width="100%" cellpadding="0" cellspacing="0" style="background:#f4f6f9;padding:40px 0;">
    <tr>
      <td align="center">

        <!-- Card -->
        <table width="600" cellpadding="0" cellspacing="0"
               style="background:#ffffff;border-radius:8px;
                      box-shadow:0 2px 8px rgba(0,0,0,.08);overflow:hidden;">

          <!-- Header -->
          <tr>
            <td style="background:#0078d4;padding:36px 40px;text-align:center;">
              <h1 style="margin:0;color:#ffffff;font-size:26px;letter-spacing:.5px;">
                Hello, {recipient_name}! 👋
              </h1>
            </td>
          </tr>

          <!-- Body -->
          <tr>
            <td style="padding:36px 40px;">
              <p style="margin:0 0 18px;color:#333333;font-size:16px;line-height:1.7;">
                {message}
              </p>
              <p style="margin:0 0 28px;color:#555555;font-size:14px;line-height:1.6;">
                If you have any questions, just reply to this email — we're always happy to help.
              </p>

              <!-- CTA Button -->
              <table cellpadding="0" cellspacing="0">
                <tr>
                  <td style="border-radius:6px;background:#0078d4;">
                    <a href="https://example.com"
                       style="display:inline-block;padding:12px 28px;
                              color:#ffffff;font-size:15px;font-weight:bold;
                              text-decoration:none;border-radius:6px;">
                      Get Started →
                    </a>
                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- Divider -->
          <tr>
            <td style="padding:0 40px;">
              <hr style="border:none;border-top:1px solid #ebebeb;margin:0;"/>
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding:24px 40px;text-align:center;">
              <p style="margin:0;color:#999999;font-size:12px;line-height:1.6;">
                You received this email because you are subscribed to our updates.<br/>
                <a href="#" style="color:#0078d4;text-decoration:none;">Unsubscribe</a>
                &nbsp;·&nbsp;
                <a href="#" style="color:#0078d4;text-decoration:none;">Privacy Policy</a>
              </p>
            </td>
          </tr>

        </table>
        <!-- /Card -->

      </td>
    </tr>
  </table>

</body>
</html>
"""


def render_notification_email(title: str, body_html: str, cta_text: str = "View Details",
                               cta_url: str = "#") -> str:
    """A compact notification-style email."""
    return f"""
<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"/></head>
<body style="margin:0;padding:0;background:#f0f0f0;font-family:Arial,sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0" style="padding:30px 0;">
    <tr><td align="center">
      <table width="560" cellpadding="0" cellspacing="0"
             style="background:#fff;border-radius:8px;overflow:hidden;
                    border-left:4px solid #0078d4;">
        <tr>
          <td style="padding:28px 32px;">
            <h2 style="margin:0 0 14px;color:#0078d4;font-size:20px;">{title}</h2>
            <div style="color:#444;font-size:15px;line-height:1.7;">{body_html}</div>
            <br/>
            <a href="{cta_url}"
               style="display:inline-block;padding:10px 22px;background:#0078d4;
                      color:#fff;border-radius:5px;text-decoration:none;font-size:14px;">
              {cta_text}
            </a>
          </td>
        </tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""
