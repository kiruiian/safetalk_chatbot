from flask import Flask, request
from groq_responses import generate_gpt_response
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    incoming_msg = request.form.get("Body")
    sender = request.form.get("From")  # Optional, useful for future personalization

    print("📥 Incoming message:", incoming_msg)

    reply = generate_gpt_response(incoming_msg, sender)
    print("🤖 Replying with:", reply)

    resp = MessagingResponse()
    resp.message(reply)
    return str(resp)

if __name__ == "__main__":
    app.run(debug=True)
