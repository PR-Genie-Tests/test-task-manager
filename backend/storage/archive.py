import shutil
import os
from datetime import datetime

class ArchiveManager:
    def __init__(self, archive_dir='archive'):
        self.archive_dir = archive_dir
        os.makedirs(archive_dir, exist_ok=True)
    
    def archive_old_tasks(self, days_old=90):
        conn = sqlite3.connect('tasks.db')
        cursor = conn.cursor()
        
        cutoff_date = (datetime.now() - timedelta(days=days_old)).strftime('%Y-%m-%d')
        
        cursor.execute("""
            SELECT * FROM tasks 
            WHERE updated_at < ? AND status IN ('completed', 'cancelled')
        """, (cutoff_date,))
        
        old_tasks = cursor.fetchall()
        
        for task in old_tasks:
            task_id = task[0]
            archive_file = f"{self.archive_dir}/task_{task_id}.json"
            with open(archive_file, 'w') as f:
                json.dump(dict(enumerate(task)), f)
        
        cursor.execute("""
            DELETE FROM tasks 
            WHERE updated_at < ? AND status IN ('completed', 'cancelled')
        """, (cutoff_date,))
        
        conn.commit()
        conn.close()
        return len(old_tasks)
