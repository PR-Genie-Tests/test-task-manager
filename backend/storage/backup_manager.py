import shutil
import zipfile
import datetime
from backend.storage.s3_client import S3Client

class BackupManager:
    def __init__(self):
        self.s3_client = S3Client()
        self.backup_dir = 'backups'
    
    def create_database_backup(self, db_path='tasks.db'):
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = f"{self.backup_dir}/tasks_{timestamp}.db"
        
        shutil.copy2(db_path, backup_file)
        
        zip_path = f"{self.backup_dir}/tasks_{timestamp}.zip"
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            zipf.write(backup_file, f"tasks_{timestamp}.db")
        
        os.remove(backup_file)
        return zip_path
    
    def upload_backup_to_s3(self, backup_path):
        return self.s3_client.upload_file(backup_path)
    
    def create_full_backup(self):
        backup_path = self.create_database_backup()
        s3_url = self.upload_backup_to_s3(backup_path)
        return {"local_path": backup_path, "s3_url": s3_url}
