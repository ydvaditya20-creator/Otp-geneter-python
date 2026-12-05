import random
from fastapi import FastAPI
import firebase_admin
from firebase_admin import credentials, messaging

app = FastAPI()

cred = credentials.Certificate("firebase-key.json")
firebase_admin.initialize_app(cred)

MOBILE_DEVICE_TOKEN = "YAHAN_APNA_COPY_KIYA_HUA_TOKEN_DALEIN"


@app.get("/send-otp")
def trigger_sms(phone: str, key: str = ""):
  if key != "mera123":  # Chhota sa security password
    return {"error": "Galat API Key"}

  otp = str(random.randint(100000, 999999))
  message = messaging.Message(
      data={"phone": phone, "message": f"Aapka OTP hai: {otp}"},
      token=MOBILE_DEVICE_TOKEN,
  )
  messaging.send(message)
  return {"status": "OTP Sent", "otp": otp}
