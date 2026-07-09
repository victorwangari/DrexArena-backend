# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from dotenv import load_dotenv
# import uuid
# import os
# import requests
# import json
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

import os
import uuid
import smtplib

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# load_dotenv()

# app = Flask(__name__)
# CORS(app, resources={r"/api/*": {"origins": "*"}})

# -------------------- ZOHO MAIL API CONFIG --------------------
# ZOHO_CLIENT_ID = os.getenv("ZOHO_CLIENT_ID")
# ZOHO_CLIENT_SECRET = os.getenv("ZOHO_CLIENT_SECRET")
# ZOHO_REFRESH_TOKEN = os.getenv("ZOHO_REFRESH_TOKEN")
# BUSINESS_EMAIL = "insta@instacarpetcleaners.com"
# ZOHO_API_BASE = "https://mail.zoho.com/api/accounts"
load_dotenv()

app = Flask(__name__)

CORS(app, resources={r"/api/*": {"origins": "*"}})

# ---------------- Gmail SMTP ----------------

SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")
SMTP_FROM = os.getenv("SMTP_FROM")

BUSINESS_EMAIL = SMTP_USER

# def get_access_token():
#     """Fetch a short-lived access token using refresh token."""
#     url = "https://accounts.zoho.com/oauth/v2/token"
#     data = {
#         "refresh_token": ZOHO_REFRESH_TOKEN,
#         "client_id": ZOHO_CLIENT_ID,
#         "client_secret": ZOHO_CLIENT_SECRET,
#         "grant_type": "refresh_token"
#     }
#     res = requests.post(url, data=data)
#     res.raise_for_status()
#     token_data = res.json()
#     return token_data.get("access_token")


# def get_primary_account_id(token):
#     """Fetch the user's primary Zoho Mail account ID."""
#     url = ZOHO_API_BASE
#     headers = {"Authorization": f"Zoho-oauthtoken {token}"}
#     response = requests.get(url, headers=headers)
#     response.raise_for_status()
#     accounts = response.json().get("data", [])
#     if not accounts:
#         raise Exception("No Zoho Mail accounts found.")
#     return accounts[0].get("accountId")


# def send_email_via_zoho(to_email, subject, content):
#     """Send email using Zoho Mail API."""
#     token = get_access_token()
#     account_id = get_primary_account_id(token)

#     url = f"{ZOHO_API_BASE}/{account_id}/messages"
#     headers = {
#         "Authorization": f"Zoho-oauthtoken {token}",
#         "Content-Type": "application/json"
#     }

#     data = {
#         "fromAddress": BUSINESS_EMAIL,
#         "toAddress": to_email,
#         "subject": subject,
#         "mailFormat": "html",
#         "content": content
#     }

#     response = requests.post(url, headers=headers, data=json.dumps(data))
#     if response.status_code != 200:
#         print("Zoho Mail API error:", response.text)
#     return response.json()

def send_email(to_email, subject, html_content):
    """
    Send HTML email using Gmail SMTP.
    """

    try:
        msg = MIMEMultipart("alternative")

        msg["Subject"] = subject
        msg["From"] = SMTP_FROM
        msg["To"] = to_email

        msg.attach(MIMEText(html_content, "html"))

        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USER, SMTP_PASS)
            server.sendmail(
                SMTP_FROM,
                to_email,
                msg.as_string()
            )

        return True

    except Exception as e:
        print("Email Error:", e)
        return False
# ----------------------- Booking Functions -----------------------

def format_booking_email(data, booking_id):
    return f"""
    <!DOCTYPE html>
    <html>
    <body style="font-family: Arial, Helvetica, sans-serif; background:#f5f5f5; padding:30px; color:#333;">

        <div style="max-width:650px; margin:auto; background:#ffffff; border-radius:12px; overflow:hidden;">

            <div style="background:#0F172A; color:white; padding:25px; text-align:center;">
                <h2 style="margin:0;">New Booking Request</h2>
                <p style="margin-top:8px;">Drex Sports Arena</p>
            </div>

            <div style="padding:30px;">

                <p>
                    A new booking request has been submitted through the website.
                </p>

                <table style="width:100%; border-collapse:collapse;">

                    <tr>
                        <td style="padding:10px; border-bottom:1px solid #ddd;"><strong>Booking ID</strong></td>
                        <td style="padding:10px; border-bottom:1px solid #ddd;">{booking_id}</td>
                    </tr>

                    <tr>
                        <td style="padding:10px; border-bottom:1px solid #ddd;"><strong>Name</strong></td>
                        <td style="padding:10px; border-bottom:1px solid #ddd;">{data.get("name")}</td>
                    </tr>

                    <tr>
                        <td style="padding:10px; border-bottom:1px solid #ddd;"><strong>Email</strong></td>
                        <td style="padding:10px; border-bottom:1px solid #ddd;">
                            <a href="mailto:{data.get('email')}">
                                {data.get("email")}
                            </a>
                        </td>
                    </tr>

                    <tr>
                        <td style="padding:10px; border-bottom:1px solid #ddd;"><strong>Phone</strong></td>
                        <td style="padding:10px; border-bottom:1px solid #ddd;">
                            <a href="tel:{data.get('phone')}">
                                {data.get("phone")}
                            </a>
                        </td>
                    </tr>

                    <tr>
                        <td style="padding:10px; border-bottom:1px solid #ddd;"><strong>Service</strong></td>
                        <td style="padding:10px; border-bottom:1px solid #ddd;">{data.get("service")}</td>
                    </tr>

                    <tr>
                        <td style="padding:10px; border-bottom:1px solid #ddd;"><strong>Date</strong></td>
                        <td style="padding:10px; border-bottom:1px solid #ddd;">{data.get("date")}</td>
                    </tr>

                    <tr>
                        <td style="padding:10px; border-bottom:1px solid #ddd;"><strong>Time</strong></td>
                        <td style="padding:10px; border-bottom:1px solid #ddd;">{data.get("time")}</td>
                    </tr>

                    <tr>
                        <td style="padding:10px; border-bottom:1px solid #ddd;"><strong>Participants</strong></td>
                        <td style="padding:10px; border-bottom:1px solid #ddd;">{data.get("participants")}</td>
                    </tr>

                    <tr>
                        <td style="padding:10px;"><strong>Notes</strong></td>
                        <td style="padding:10px;">{data.get("notes") or "None"}</td>
                    </tr>

                </table>

            </div>

        </div>

    </body>
    </html>
    """


def format_confirmation_email(data, booking_id):
    return f"""
    <!DOCTYPE html>
    <html>

    <body style="font-family:Arial,Helvetica,sans-serif;background:#f5f5f5;padding:30px;">

        <div style="max-width:650px;margin:auto;background:white;border-radius:12px;overflow:hidden;">

            <div style="background:#DC2626;color:white;padding:25px;text-align:center;">
                <h2>Booking Confirmation</h2>
                <p>Drex Sports Arena</p>
            </div>

            <div style="padding:30px;">

                <p>Hello <strong>{data.get("name")}</strong>,</p>

                <p>
                    Thank you for choosing
                    <strong>Drex Sports Arena</strong>.
                </p>

                <p>
                    Your booking request has been received successfully.
                </p>

                <p>

                    <strong>Booking ID:</strong>

                    {booking_id}

                </p>

                <h3>Booking Details</h3>

                <ul>

                    <li>
                        <strong>Service:</strong>
                        {data.get("service")}
                    </li>

                    <li>
                        <strong>Date:</strong>
                        {data.get("date")}
                    </li>

                    <li>
                        <strong>Time:</strong>
                        {data.get("time")}
                    </li>

                    <li>
                        <strong>Participants:</strong>
                        {data.get("participants")}
                    </li>

                    <li>
                        <strong>Notes:</strong>
                        {data.get("notes") or "None"}
                    </li>

                </ul>

                <p>
                    Our team will review your request and contact you shortly to
                    confirm your reservation.
                </p>

                <hr>

                <p>

                    📞 +254 116 065 554

                    <br><br>

                    Thank you for choosing
                    <strong>Drex Sports Arena.</strong>

                </p>

            </div>

        </div>

    </body>

    </html>
    """

@app.route("/api/bookings", methods=["POST"])
def book_service():
    data = request.get_json()
    try:
        booking_id = "BK" + str(uuid.uuid4())[:8].upper()

        # Send to business
        send_email(
            BUSINESS_EMAIL,
            f"New Booking from {data.get('name')} (ID: {booking_id})",
            format_booking_email(data, booking_id)
        )

        # Send confirmation to client
        user_email = data.get("email")
        if user_email:
            send_email(
                user_email,
                "Booking Confirmation - Drex Sports Arena",
                format_confirmation_email(data, booking_id)
            )

        return jsonify({
    "success": True,
    "message": "Booking submitted successfully.",
    "bookingId": booking_id
}), 200

    except Exception as e:
        print("Booking Error:", e)
        return jsonify({"error": str(e)}), 500


# ----------------------- Contact Functions -----------------------

def format_contact_email(data):
    return f"""
    <!DOCTYPE html>
    <html>

    <body style="font-family:Arial,Helvetica,sans-serif;background:#f5f5f5;padding:30px;">

        <div style="max-width:650px;margin:auto;background:white;border-radius:12px;overflow:hidden;">

            <div style="background:#0F172A;color:white;padding:25px;text-align:center;">
                <h2>New Contact Message</h2>
                <p>Drex Sports Arena</p>
            </div>

            <div style="padding:30px;">

                <table style="width:100%;border-collapse:collapse;">

                    <tr>
                        <td style="padding:12px;border-bottom:1px solid #ddd;">
                            <strong>Name</strong>
                        </td>

                        <td style="padding:12px;border-bottom:1px solid #ddd;">
                            {data.get("name")}
                        </td>
                    </tr>

                    <tr>
                        <td style="padding:12px;border-bottom:1px solid #ddd;">
                            <strong>Email</strong>
                        </td>

                        <td style="padding:12px;border-bottom:1px solid #ddd;">
                            <a href="mailto:{data.get('email')}">
                                {data.get("email")}
                            </a>
                        </td>
                    </tr>

                </table>

                <h3 style="margin-top:30px;">
                    Message
                </h3>

                <div style="background:#f8f8f8;padding:20px;border-radius:8px;line-height:1.7;">

                    {data.get("message")}

                </div>

            </div>

        </div>

    </body>

    </html>
    """


def format_contact_confirmation_email(data):
    return f"""
    <!DOCTYPE html>
    <html>

    <body style="font-family:Arial,Helvetica,sans-serif;background:#f5f5f5;padding:30px;">

        <div style="max-width:650px;margin:auto;background:white;border-radius:12px;overflow:hidden;">

            <div style="background:#DC2626;color:white;padding:25px;text-align:center;">

                <h2>We've Received Your Message</h2>

                <p>Drex Sports Arena</p>

            </div>

            <div style="padding:30px;">

                <p>

                    Hi <strong>{data.get("name")}</strong>,

                </p>

                <p>

                    Thank you for contacting
                    <strong>Drex Sports Arena.</strong>

                </p>

                <p>

                    We have successfully received your message.

                </p>

                <p>

                    One of our team members will respond as soon as possible.

                </p>

                <h3>Your Message</h3>

                <div style="background:#f8f8f8;padding:20px;border-radius:8px;line-height:1.7;">

                    {data.get("message")}

                </div>

                <hr style="margin:30px 0;">

                <p>

                    📞 +254 116 065 554

                    <br>

                    📧 drexxsportsarena@gmail.com

                </p>

                <p>

                    Thank you for choosing
                    <strong>Drex Sports Arena.</strong>

                </p>

            </div>

        </div>

    </body>

    </html>
    """


@app.route("/api/contact", methods=["POST"])
def contact_us():

    data = request.get_json()

    try:

        send_email(
            BUSINESS_EMAIL,
            f"New Contact Message from {data.get('name')}",
            format_contact_email(data)
        )

        if data.get("email"):

            send_email(
                data.get("email"),
                "We've Received Your Message - Drex Sports Arena",
                format_contact_confirmation_email(data)
            )

        return jsonify({
            "success": True,
            "message": "Message sent successfully."
        }), 200

    except Exception as e:

        print(e)

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
