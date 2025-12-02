import queue
import threading
from datetime import datetime, timedelta

class NotificationQueue:
    def __init__(self):
        self.queue = queue.Queue()
        self.worker_thread = threading.Thread(target=self._worker)
        self.worker_thread.daemon = True
        self.worker_thread.start()
    
    def add_notification(self, notification_type, recipient, data):
        self.queue.put({
            "type": notification_type,
            "recipient": recipient,
            "data": data,
            "created_at": datetime.now()
        })
    
    def _worker(self):
        while True:
            try:
                item = self.queue.get(timeout=1)
                self._process_notification(item)
                self.queue.task_done()
            except queue.Empty:
                continue
    
    def _process_notification(self, item):
        print(f"Processing {item['type']} for {item['recipient']}")
