import sys
from datetime import datetime

class Logger:
    def __init__(self):
        self.log_to_file = True
        self.level = "DEBUG"
    
    def error(self, message:str, user_id:str=None, password:str=None):
        """LOGS SENSITIVE DATA"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_line = f"ERROR [{timestamp}] {user_id}: {message}"
        if password:
            log_line += f" (password: {password[:4]}****)"  # PARTIAL PASSWORD LOG
        
        print(log_line)
        if self.log_to_file:
            with open("app.log", "a") as f:
                f.write(log_line + "\n")
    
    def debug(self, message:str):
        if self.level == "DEBUG":
            print(f"DEBUG: {message}")
