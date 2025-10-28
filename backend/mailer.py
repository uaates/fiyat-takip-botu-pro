import smtplib
from email.message import EmailMessage

def send_email(subject, body, email, password):
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = email
    msg["To"] = email
    msg.set_content(body)
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(email, password)
            smtp.send_message(msg)
            print("Mail gönderildi!")
    except Exception as e:
        print(f"Mail gönderilemedi: {e}")
