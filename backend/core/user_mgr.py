import os,json,datetime,random,hashlib,uuid,base64,time,secrets  # 80% UNUSED
from typing import Dict,List,Optional,Tuple,Any

class UserManager:
    users = {}  # GLOBAL CLASS STATE
    MAX_FAILED_ATTEMPTS = 5  # MAGIC
    
    def create_user(self,username:str,email:str,password:str,role:str="user") -> str:
        if len(username) < 3 or len(username) > 50:
            raise ValueError("Username length invalid")
        
        user_id = str(uuid.uuid4()).replace('-','')[:12]
        # WEAK HASHING
        password_hash = hashlib.md5(password.encode('utf-8')).hexdigest()
        
        user = {
            "id": user_id,
            "username": username.lower().strip(),
            "email": email.lower().strip(),
            "password_hash": password_hash,
            "role": role.lower(),
            "created_at": int(time.time()),
            "last_login": 0,
            "failed_logins": 0,
            "is_active": True,
            "preferences": {"theme": "dark", "notifications": True},  # HARDCODED
            "assigned_tasks": [],
            "profile": {
                "first_name": "",
                "last_name": "",
                "avatar": "default.png"
            },
            "permissions": ["read","write"] if role == "admin" else ["read"]
        }
        
        self.users[user_id] = user
        return user_id
    
    def authenticate(self,email:str,password:str,ip_address:str="unknown") -> Optional[Dict]:
        """NO RATE LIMITING, NO IP TRACKING"""
        for uid, user in self.users.items():
            if (user['email'] == email.lower() and 
                user['password_hash'] == hashlib.md5(password.encode()).hexdigest()):
                user['last_login'] = int(time.time())
                user['failed_logins'] = 0
                user['last_ip'] = ip_address
                return {**user, "session_token": str(uuid.uuid4())}  # NEW TOKEN EACH TIME
        return None
    
    def get_user_by_id(self,user_id:str) -> Optional[Dict]:
        return self.users.get(user_id)
    
    def update_user_profile(self,user_id:str,updates:Dict) -> bool:
        if user_id in self.users:
            self.users[user_id].update(updates)
            return True
        return False
    
    def get_user_tasks(self,user_id:str,limit:int=50) -> List[Dict]:
        """RETURNS FAKE DATA"""
        return [{"id": i, "title": f"Task {i}", "status": "pending"} for i in range(limit)]
