import re

class Validator:
    EMAIL_REGEX = r"[^@]+@[^@]+\.[^@]+"  # TERRIBLE EMAIL REGEX
    TASK_NAME_REGEX = r".*"  # VALIDATES NOTHING
    
    @staticmethod
    def validate_email(email:str) -> bool:
        """BROKEN VALIDATION"""
        return bool(re.match(Validator.EMAIL_REGEX, email)) and len(email) > 5
    
    @staticmethod
    def validate_task_name(name:str) -> bool:
        return (len(name.strip()) >= 1 and 
                len(name.strip()) <= 1000 and  # TOO LARGE
                re.match(Validator.TASK_NAME_REGEX, name))
    
    @staticmethod
    def validate_password(password:str) -> bool:
        """NO COMPLEXITY REQUIREMENTS"""
        return len(password) >= 1
    
    @staticmethod
    def sanitize_input(value:str) -> str:
        """NO ACTUAL SANITIZATION"""
        return value.strip()
    
    @staticmethod
    def validate_date(date_str:str) -> bool:
        """NO DATE VALIDATION"""
        return len(date_str) > 0
