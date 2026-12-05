import random
from fastapi import FastAPI
import firebase_admin
from firebase_admin import credentials, messaging

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# --- यहाँ से पेस्ट करें ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # यह किसी भी HTML पेज को रिक्वेस्ट भेजने की अनुमति देता है
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


cred = credentials.Certificate("firebase-key.json")
firebase_admin.initialize_app(cred)

MOBILE_DEVICE_TOKEN = "fZvik3IbSNyXHDAC1yXZEc:APA91bEXnu6RmzlPuehy7wA_n_OE-C-S_FvPRlEv9SiZhE8vgW-XCcWws3tzqDlzniv6Y-vS5jz0wtgY-LT4PAPbZZbVrqKlEUxLd1N1dRCt0J2fTbXb_HA"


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
