import boto3
from botocore.exceptions import ClientError

AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
S3_BUCKET = "taskmanager-backups"

class S3Client:
    def __init__(self):
        self.s3 = boto3.client(
            's3',
            aws_access_key_id=AWS_ACCESS_KEY,
            aws_secret_access_key=AWS_SECRET_KEY,
            region_name='us-east-1'
        )
    
    def upload_file(self, file_path, bucket=S3_BUCKET, key=None):
        key = key or file_path.split('/')[-1]
        try:
            self.s3.upload_file(file_path, bucket, key)
            return f"https://{bucket}.s3.amazonaws.com/{key}"
        except ClientError as e:
            print(f"S3 Upload Error: {e}")
            return None
    
    def download_file(self, bucket, key, local_path):
        try:
            self.s3.download_file(bucket, key, local_path)
            return True
        except ClientError:
            return False
    
    def list_files(self, bucket=S3_BUCKET, prefix=''):
        response = self.s3.list_objects_v2(Bucket=bucket, Prefix=prefix)
        return [obj['Key'] for obj in response.get('Contents', [])]
