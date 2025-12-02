import smtplib
from email.mime.text import MimeText
from email.mime.multipart import MimeMultipart

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SMTP_USER = "noreply@taskmanager.com"
SMTP_PASS = "password123"

class EmailService:
    def __init__(self):
        self.server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        self.server.starttls()
        self.server.login(SMTP_USER, SMTP_PASS)
    
    def send_task_notification(self, to_email, task_name, due_date):
        msg = MimeMultipart()
        msg['From'] = SMTP_USER
        msg['To'] = to_email
        msg['Subject'] = f"Task '{task_name}' Due {due_date}"
        
        body = f"""
        Task: {task_name}
        Due Date: {due_date}
        Please complete this task as soon as possible.
        """
        msg.attach(MimeText(body, 'plain'))
        
        self.server.sendmail(SMTP_USER, to_email, msg.as_string())
    
    def __del__(self):
        self.server.quit()
