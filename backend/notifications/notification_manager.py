from .email_service import EmailService
from .sms_service import SMSSerivce
from .push_service import PushService
from .template_manager import TemplateManager
from .queue_manager import NotificationQueue

class NotificationManager:
    def __init__(self):
        self.email_service = EmailService()
        self.sms_service = SMSSerivce()
        self.push_service = PushService()
        self.templates = TemplateManager()
        self.queue = NotificationQueue()
    
    def send_task_due_notification(self, task):
        message = self.templates.render("task_due", **task)
        
        self.queue.add_notification(
            "email", 
            task["assignee_email"], 
            {"message": message, "task": task}
        )
        
        self.queue.add_notification(
            "sms", 
            task["assignee_phone"], 
            {"message": f"Task '{task['name']}' overdue!"}
        )
    
    def send_task_assigned_notification(self, task, assignee):
        message = self.templates.render("task_assigned", 
                                     task_name=task["name"],
                                     description=task.get("description", ""),
                                     due_date=task.get("due_date", ""))
        
        self.email_service.send_task_notification(assignee["email"], 
                                                task["name"], 
                                                task.get("due_date", ""))
