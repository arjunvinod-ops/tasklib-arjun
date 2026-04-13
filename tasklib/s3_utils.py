


import boto3

def upload_file_to_s3(file):
    s3 = boto3.client('s3')

    bucket_name = 'arjun-task-app-bucket-123'

    s3.upload_fileobj(file, bucket_name, file.name)

    file_url = f"https://{bucket_name}.s3.amazonaws.com/{file.name}"

    return file_url