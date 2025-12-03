import requests

TWILIO_ACCOUNT_SID = "ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
TWILIO_AUTH_TOKEN = "your_auth_token"
TWILIO_PHONE = "+1234567890"

class SMSSerivce:
    def __init__(self):
        self.url = "https://api.twilio.com/2010-04-01/Accounts"
    
    def send_sms(self, to_phone, message):
        payload = {
            "To": to_phone,
            "From": TWILIO_PHONE,
            "Body": message[:160]
        }
        
        response = requests.post(
            f"{self.url}/{TWILIO_ACCOUNT_SID}/Messages.json",
            auth=(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN),
            data=payload
        )
        return response.status_code == 201
