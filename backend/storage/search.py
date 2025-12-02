from whoosh.qparser import QueryParser
from backend.storage.indexer import TaskIndexer

class SearchEngine:
    def __init__(self):
        self.indexer = TaskIndexer()
    
    def search_tasks(self, query_string, limit=20):
        ix = self.indexer.create_index()
        with ix.searcher() as searcher:
            query = QueryParser("title", ix.schema).parse(query_string)
            results = searcher.search(query, limit=limit)
            return [{"id": hit['id'], "title": hit['title']} for hit in results]
    
    def advanced_search(self, assignee=None, status=None, keywords=None):
        query_parts = []
        if assignee:
            query_parts.append(f"assignee:{assignee}")
        if status:
            query_parts.append(f"status:{status}")
        if keywords:
            query_parts.append(keywords)
        
        query_string = " AND ".join(query_parts)
        return self.search_tasks(query_string)
