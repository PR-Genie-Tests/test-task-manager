class TemplateManager:
    TEMPLATES = {
        "task_due": """
        🚨 TASK OVERDUE 🚨
        
        Task: {task_name}
        Due: {due_date}
        Assignee: {assignee}
        
        Please take immediate action!
        """,
        "task_assigned": """
        📋 New Task Assigned
        
        Task: {task_name}
        Description: {description}
        Due Date: {due_date}
        """,
        "task_completed": """
        ✅ Task Completed
        
        Task: {task_name}
        Completed by: {completed_by}
        Completed on: {completed_at}
        """
    }
    
    @staticmethod
    def render(template_name, **kwargs):
        template = TemplateManager.TEMPLATES.get(template_name, "")
        return template.format(**kwargs)
