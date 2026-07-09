from flask import Flask, request, jsonify
from flask_mail import Mail, Message
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

# Configure Flask-Mail
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('EMAIL_USER')
app.config['MAIL_PASSWORD'] = os.environ.get('EMAIL_PASS')
app.config['MAIL_DEFAULT_SENDER'] = app.config['MAIL_USERNAME']

mail = Mail(app)

BUSINESS_EMAIL = 'instacarpetcleaners@gmail.com'


def format_contact_email(data):
    return f"""
New Contact Message Received:

Full Name: {data.get('name')}
Email: {data.get('email')}
Phone Number: {data.get('phone')}
Subject: {data.get('subject')}
Message:
{data.get('message')}
"""


def format_acknowledgment_email(data):
    return f"""
Hi {data.get('name')},

Thank you for reaching out to Insta Carpet Cleaners. 

We have received your message and will get back to you shortly.

Here’s a summary of your message:
- Subject: {data.get('subject')}
- Message: {data.get('message')}

If you need to speak to us urgently, you can call us directly at 0726507488 or 0751433086.

Best regards,  
Insta Carpet Cleaners Team
"""


@app.route('/api/contact', methods=['POST'])
def contact_us():
    data = request.form.to_dict()

    try:
        # Send message to business
        msg_to_business = Message(
            subject=f"Contact Form Message - {data.get('subject')}",
            recipients=[BUSINESS_EMAIL],
            body=format_contact_email(data)
        )
        mail.send(msg_to_business)

        # Acknowledge user if email provided
        user_email = data.get('email')
        if user_email:
            msg_to_user = Message(
                subject="We Received Your Message - Insta Carpet Cleaners",
                recipients=[user_email],
                body=format_acknowledgment_email(data)
            )
            mail.send(msg_to_user)

        return jsonify({"message": "Message sent successfully"}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
