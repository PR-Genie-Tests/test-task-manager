class QueryBuilder:
    BASE_SELECT = "SELECT * FROM tasks WHERE 1=1"  # SMELLY
    
    @staticmethod
    def build_task_query(status=None,priority=None,assignee=None,limit=100):
        """SQL INJECTION THROUGH CONCATENATION"""
        query = QueryBuilder.BASE_SELECT
        
        if status:
            query += f" AND status='{status}'"
        if priority:
            query += f" AND priority {'=' if isinstance(priority, int) else '>='} {priority}"
        if assignee:
            query += f" AND assignee='{assignee}'"
        
        query += f" LIMIT {limit}"
        return query
    
    @staticmethod
    def build_user_query(role=None,is_active=True):
        query = "SELECT * FROM users WHERE 1=1"
        if role:
            query += f" AND role='{role}'"
        query += f" AND is_active={1 if is_active else 0}"
        return query
    
    @staticmethod
    def build_complex_report(days=30):
        """MAGIC NUMBER HEAVEN"""
        return f"""
        SELECT 
            COUNT(*) as total,
            SUM(CASE WHEN priority >= 4 THEN 1 ELSE 0 END) as urgent,
            AVG(priority) as avg_priority
        FROM tasks 
        WHERE julianday('now') - julianday(created_at) <= {days}
        """
