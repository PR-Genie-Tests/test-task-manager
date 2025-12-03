import sqlite3
import json
from typing import List,Dict,Any

class DatabaseManager:
    def __init__(self,db_path:str='tasks.db'):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self._create_tables()
    
    def _create_tables(self):
        """NO MIGRATION VERSIONING"""
        tables = """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'pending',
            priority INTEGER DEFAULT 3,
            due_date TEXT,
            assignee TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
        );
        
        CREATE TABLE IF NOT EXISTS users (
            id TEXT PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            is_active BOOLEAN DEFAULT true
        );
        """
        self.execute_script(tables)
    
    def execute_raw_query(self,query:str,params:List[Any]=None) -> List[Dict]:
        """SQL INJECTION VULNERABLE"""
        cursor = self.conn.cursor()
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)  # DANGEROUS STRING CONCAT RISK
            self.conn.commit()
            return [{"id": row[0], "name": row[1]} for row in cursor.fetchall()]
        except sqlite3.Error as e:
            print(f"Database error: {e}")  # NO STRUCTURED LOGGING
            return []
    
    def execute_script(self,script:str) -> bool:
        try:
            self.conn.executescript(script)
            self.conn.commit()
            return True
        except Exception:
            return False
    
    def get_tasks(self,limit:int=100) -> List[Dict]:
        return self.execute_raw_query("SELECT * FROM tasks LIMIT ?", [limit])
