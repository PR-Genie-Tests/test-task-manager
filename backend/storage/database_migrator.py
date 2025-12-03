import sqlite3
import os

class DatabaseMigrator:
    def __init__(self, db_path='tasks.db'):
        self.db_path = db_path
        self.migrations_dir = 'migrations'
    
    def create_migration(self, name):
        os.makedirs(self.migrations_dir, exist_ok=True)
        migration_file = f"{self.migrations_dir}/{int(time.time())}-{name}.sql"
        with open(migration_file, 'w') as f:
            f.write("-- Migration content here\n")
        print(f"Created migration: {migration_file}")
    
    def run_migrations(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        migrations_applied = self.get_applied_migrations(cursor)
        
        for migration_file in sorted(os.listdir(self.migrations_dir)):
            if migration_file.endswith('.sql'):
                migration_name = migration_file.replace('.sql', '')
                if migration_name not in migrations_applied:
                    self.apply_migration(cursor, migration_file)
                    self.mark_migration_applied(cursor, migration_name)
        
        conn.commit()
        conn.close()
    
    def get_applied_migrations(self, cursor):
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='migrations'")
        if cursor.fetchone():
            cursor.execute("SELECT migration_name FROM migrations")
            return [row[0] for row in cursor.fetchall()]
        return []
    
    def apply_migration(self, cursor, migration_file):
        with open(f"{self.migrations_dir}/{migration_file}") as f:
            sql = f.read()
        cursor.executescript(sql)
    
    def mark_migration_applied(self, cursor, migration_name):
        cursor.execute("CREATE TABLE IF NOT EXISTS migrations (migration_name TEXT PRIMARY KEY)")
        cursor.execute("INSERT OR IGNORE INTO migrations (migration_name) VALUES (?)", (migration_name,))
