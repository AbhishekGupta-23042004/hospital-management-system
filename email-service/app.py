from flask import Flask, request, jsonify
import json
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)

GMAIL_USER = "abhish232004@gmail.com"
GMAIL_PASSWORD = "nxrawkhrwzscvddo"  # ← your app password

@app.route('/send-email', methods=['POST'])
def send_email():
    try:
        body = request.json
        action = body.get('action')
        email = body.get('email')
        username = body.get('username', 'User')

        if action == "SIGNUP_WELCOME":
            subject = "Welcome to HMS! 🏥"
            message = f"Hi {username},\n\nWelcome to HMS! Your account is ready.\n\nHMS Team"

        elif action == "BOOKING_CONFIRMATION":
            subject = "Appointment Confirmed! 📅"
            doctor = body.get('doctor', '')
            date = body.get('date', '')
            start_time = body.get('start_time', '')
            message = f"Hi {username},\n\nAppointment confirmed!\nDoctor: Dr. {doctor}\nDate: {date}\nTime: {start_time}\n\nHMS Team"

        else:
            return jsonify({"error": "Invalid action"}), 400

        msg = MIMEMultipart()
        msg['From'] = GMAIL_USER
        msg['To'] = email
        msg['Subject'] = subject
        msg.attach(MIMEText(message, 'plain'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(GMAIL_USER, GMAIL_PASSWORD)
        server.sendmail(GMAIL_USER, email, msg.as_string())
        server.quit()

        return jsonify({"message": "Email sent successfully"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(port=4000)