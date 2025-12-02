import sqlite3
from whoosh.index import create_in
from whoosh.fields import Schema, TEXT, ID, DATETIME

class TaskIndexer:
    def __init__(self, index_dir='index'):
        self.index_dir = index_dir
        self.schema = Schema(
            id=ID(stored=True),
            title=TEXT(stored=True),
            content=TEXT,
            assignee=TEXT,
            status=TEXT,
            created=DATETIME(stored=True)
        )
    
    def create_index(self):
        if not os.path.exists(self.index_dir):
            os.mkdir(self.index_dir)
            ix = create_in(self.index_dir, self.schema)
        else:
            ix = open_dir(self.index_dir)
        return ix
    
    def index_task(self, task):
        ix = self.create_index()
        writer = ix.writer()
        writer.add_document(
            id=str(task['id']),
            title=task['name'],
            content=task.get('description', ''),
            assignee=task.get('assignee', ''),
            status=task.get('status', ''),
            created=datetime.now()
        )
        writer.commit()
