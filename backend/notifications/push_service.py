import requests
import json

FCM_SERVER_KEY = "AAAAyour-fcm-server-key-here"
FCM_URL = "https://fcm.googleapis.com/fcm/send"

class PushService:
    def send_push(self, device_token, title, body):
        headers = {
            "Authorization": f"key={FCM_SERVER_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "to": device_token,
            "notification": {
                "title": title,
                "body": body,
                "sound": "default"
            },
            "data": {
                "click_action": "FLUTTER_NOTIFICATION_CLICK"
            }
        }
        
        response = requests.post(FCM_URL, headers=headers, data=json.dumps(payload))
        return response.status_code == 200
