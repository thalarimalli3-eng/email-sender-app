"""
app.py – Flask web interface for the HTML Email Sender
Render.com కి deploy చేయడానికి ఒక simple web server కావాలి
"""

from flask import Flask, request, jsonify, render_template_string
from email_sender import send_email
from templates import render_welcome_email, render_notification_email

app = Flask(__name__)

# ── Simple Web UI ──────────────────────────────────────────────────────────────
HOME_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width,initial-scale=1"/>
  <title>📧 Email Sender</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { font-family: Arial, sans-serif; background: #f4f6f9; display: flex;
           justify-content: center; align-items: center; min-height: 100vh; padding: 20px; }
    .card { background: #fff; border-radius: 10px; box-shadow: 0 4px 16px rgba(0,0,0,.1);
            padding: 40px; width: 100%; max-width: 520px; }
    h1 { color: #0078d4; margin-bottom: 24px; font-size: 22px; }
    label { display: block; margin-bottom: 6px; color: #444; font-size: 14px; font-weight: bold; }
    input, textarea, select {
      width: 100%; padding: 10px 14px; border: 1px solid #ddd; border-radius: 6px;
      font-size: 14px; margin-bottom: 18px; outline: none; transition: border .2s;
    }
    input:focus, textarea:focus, select:focus { border-color: #0078d4; }
    textarea { resize: vertical; min-height: 100px; }
    button {
      width: 100%; padding: 12px; background: #0078d4; color: #fff;
      border: none; border-radius: 6px; font-size: 16px; cursor: pointer;
      transition: background .2s;
    }
    button:hover { background: #005fa3; }
    #status { margin-top: 16px; padding: 12px; border-radius: 6px;
              font-size: 14px; display: none; }
    .success { background: #e6f4ea; color: #2d6a2d; }
    .error   { background: #fdecea; color: #a62626; }
  </style>
</head>
<body>
  <div class="card">
    <h1>📧 HTML Email Sender</h1>

    <label>To (Recipient Email)</label>
    <input type="email" id="to" placeholder="recipient@example.com"/>

    <label>Subject</label>
    <input type="text" id="subject" placeholder="Your subject here"/>

    <label>Template</label>
    <select id="template">
      <option value="welcome">Welcome Email</option>
      <option value="notification">Notification Email</option>
    </select>

    <label>Recipient Name</label>
    <input type="text" id="name" placeholder="Alice"/>

    <label>Message / Body</label>
    <textarea id="message" placeholder="Write your message here..."></textarea>

    <button onclick="sendMail()">Send Email 🚀</button>
    <div id="status"></div>
  </div>

  <script>
    async function sendMail() {
      const btn = document.querySelector('button');
      btn.textContent = 'Sending…';
      btn.disabled = true;

      const payload = {
        to:       document.getElementById('to').value,
        subject:  document.getElementById('subject').value,
        template: document.getElementById('template').value,
        name:     document.getElementById('name').value,
        message:  document.getElementById('message').value,
      };

      try {
        const res  = await fetch('/send', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });
        const data = await res.json();
        const el   = document.getElementById('status');
        el.style.display = 'block';
        if (data.success) {
          el.className = 'success';
          el.textContent = '✅ Email sent successfully!';
        } else {
          el.className = 'error';
          el.textContent = '❌ Error: ' + data.error;
        }
      } catch(e) {
        document.getElementById('status').textContent = '❌ Network error';
      }

      btn.textContent = 'Send Email 🚀';
      btn.disabled = false;
    }
  </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HOME_HTML)


@app.route("/send", methods=["POST"])
def send():
    data = request.get_json()
    try:
        to       = data.get("to", "")
        subject  = data.get("subject", "No Subject")
        template = data.get("template", "welcome")
        name     = data.get("name", "User")
        message  = data.get("message", "")

        if template == "welcome":
            html_body = render_welcome_email(name, message)
        else:
            html_body = render_notification_email(subject, f"<p>{message}</p>")

        send_email(to=to, subject=subject, html_body=html_body)
        return jsonify({"success": True})

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
