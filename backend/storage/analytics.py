import sqlite3
from datetime import datetime, timedelta
import pandas as pd

class AnalyticsEngine:
    def __init__(self, db_path='tasks.db'):
        self.db_path = db_path
    
    def get_task_completion_rate(self, days=30):
        conn = sqlite3.connect(self.db_path)
        query = """
        SELECT 
            COUNT(*) as total_tasks,
            SUM(CASE WHEN status = 'completed' THEN 1 ELSE 0 END) as completed
        FROM tasks 
        WHERE created_at >= datetime('now', '-{} days')
        """.format(days)
        
        df = pd.read_sql_query(query, conn)
        conn.close()
        
        if df['total_tasks'].iloc[0] > 0:
            rate = df['completed'].iloc[0] / df['total_tasks'].iloc[0] * 100
            return {"completion_rate": rate, "period_days": days}
        return {"completion_rate": 0, "period_days": days}
    
    def get_user_productivity(self, user_id):
        conn = sqlite3.connect(self.db_path)
        query = """
        SELECT 
            COUNT(*) as total_assigned,
            SUM(CASE WHEN status = 'completed' THEN 1 ELSE 0 END) as completed
        FROM tasks WHERE assignee = ?
        """
        
        df = pd.read_sql_query(query, (user_id,), conn)
        conn.close()
        return df.to_dict('records')[0]
