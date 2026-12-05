import random
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import firebase_admin
from firebase_admin import credentials, messaging

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Firebase initialize karein
if not firebase_admin._apps:
  cred = credentials.Certificate("firebase-key.json")
  firebase_admin.initialize_app(cred)

# Apne mobile app se copy kiya hua naya token yahan dalein
MOBILE_DEVICE_TOKEN = "fZvik3IbSNyXHDAC1yXZEc:APA91bEXnu6RmzlPuehy7wA_n_OE-C-S_FvPRlEv9SiZhE8vgW-XCcWws3tzqDlzniv6Y-vS5jz0wtgY-LT4PAPbZZbVrqKlEUxLd1N1dRCt0J2fTbXb_HA"


@app.get("/")
def home():
  return {"status": "Server Live Hai ✅"}


@app.get("/send-otp")
def trigger_sms(phone: str, key: str = ""):
  if key != "mera123":
    return {"error": "Galat API Key"}

  try:
    otp = str(random.randint(100000, 999999))
    message = messaging.Message(
        data={"phone": phone, "message": f"Aapka OTP hai: {otp}"},
        android=messaging.AndroidConfig(priority="high"),
        token=MOBILE_DEVICE_TOKEN,
    )
    response = messaging.send(message)
    return {"status": "OTP Sent ✅", "otp": otp, "message_id": response}
  except Exception as e:
    # Ab Internal Server Error ki jagah exact kaaran screen par dikhega
    return {"status": "Error ❌", "reason": str(e)}
