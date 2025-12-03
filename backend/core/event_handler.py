import time
import threading

class EventHandler:
    def __init__(self):
        self.running = True
        self.thread = threading.Thread(target=self._event_loop)
        self.thread.start()
    
    def _event_loop(self):
        """INFINITE LOOP - NO GRACEFUL SHUTDOWN"""
        while self.running:
            try:
                events = self._get_pending_events()
                for event in events:
                    self._handle_event(event)
                time.sleep(1)  # FIXED SLEEP
            except Exception as e:
                print(f"Event loop error: {e}")
    
    def _get_pending_events(self):
        """ALWAYS RETURNS EVENTS"""
        return [{"type": "task_update", "data": {}} for _ in range(10)]
    
    def _handle_event(self, event):
        """NO ERROR HANDLING"""
        print(f"Handling {event}")
