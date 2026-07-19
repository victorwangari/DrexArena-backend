from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

import uuid
import os
import requests


load_dotenv()


app = Flask(__name__)


CORS(
    app,
    resources={
        r"/api/*": {
            "origins": "*"
        }
    }
)



# ==================================================
#              ZOHO MAIL API CONFIG
# ==================================================

ZOHO_CLIENT_ID = os.getenv("ZOHO_CLIENT_ID")
ZOHO_CLIENT_SECRET = os.getenv("ZOHO_CLIENT_SECRET")
ZOHO_REFRESH_TOKEN = os.getenv("ZOHO_REFRESH_TOKEN")
ZOHO_ACCOUNT_ID = os.getenv("ZOHO_ACCOUNT_ID")


BUSINESS_EMAIL = "info@drexsportsarena.com"



ZOHO_TOKEN_URL = "https://accounts.zoho.com/oauth/v2/token"

ZOHO_MAIL_URL = (
    f"https://mail.zoho.com/api/accounts/"
    f"{ZOHO_ACCOUNT_ID}/messages"
)



# ==================================================
#             GENERATE ACCESS TOKEN
# ==================================================

def get_access_token():
    data = {
        "refresh_token": ZOHO_REFRESH_TOKEN,
        "client_id": ZOHO_CLIENT_ID,
        "client_secret": ZOHO_CLIENT_SECRET,
        "grant_type": "refresh_token"
    }

    response = requests.post(
        ZOHO_TOKEN_URL,
        data=data
    )

    print("===== ZOHO TOKEN RESPONSE =====")
    print(response.status_code)
    print(response.text)
    print("===============================")

    result = response.json()

    if "access_token" not in result:
        raise Exception(f"Zoho Token Error: {result}")

    return result["access_token"]





# ==================================================
#              SEND EMAIL USING ZOHO
# ==================================================

def send_email(to_email, subject, content):

    try:

        token = get_access_token()



        headers = {

            "Authorization":
            f"Zoho-oauthtoken {token}",

            "Content-Type":
            "application/json"

        }



        payload = {

            "fromAddress":
            BUSINESS_EMAIL,


            "toAddress":
            to_email,


            "subject":
            subject,


            "mailFormat":
            "html",


            "content":
            content

        }



        response = requests.post(

            ZOHO_MAIL_URL,

            headers=headers,

            json=payload

        )



        if response.status_code != 200:

            print(
                "Zoho API Error:",
                response.text
            )

            return False



        print(
            "Email sent:",
            response.json()
        )


        return True

    except Exception as error:

        print(
            "Email Error:",
            error
        )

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
                    <tr>
                        <td style="padding:12px;border-bottom:1px solid #ddd;">
                            <strong>Phone Number</strong>
                        </td>
                        <td style="padding:12px;border-bottom:1px solid #ddd;">
                            <a href="tel:{data.get('phone')}">
                                {data.get("phone")}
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
