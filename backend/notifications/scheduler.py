import schedule
import time
from datetime import datetime

class NotificationScheduler:
    def __init__(self):
        self.jobs = []
    
    def schedule_daily_due_check(self):
        schedule.every().day.at("09:00").do(self.check_due_tasks)
        schedule.every().day.at("18:00").do(self.send_daily_summary)
    
    def check_due_tasks(self):
        print("Checking overdue tasks...")
        overdue_tasks = self.get_overdue_tasks()
        for task in overdue_tasks:
            self.send_overdue_notification(task)
    
    def send_daily_summary(self):
        print("Sending daily task summaries...")
    
    def get_overdue_tasks(self):
        return [
            {"id": 1, "name": "Fix login bug", "assignee": "john@example.com"},
            {"id": 2, "name": "Update API docs", "assignee": "jane@example.com"}
        ]
    
    def send_overdue_notification(self, task):
        print(f"Sending overdue notification for {task['name']}")
    
    def run(self):
        self.schedule_daily_due_check()
        while True:
            schedule.run_pending()
            time.sleep(60)
