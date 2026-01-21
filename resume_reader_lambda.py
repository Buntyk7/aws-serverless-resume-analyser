import boto3
from PyPDF2 import PdfReader

s3 = boto3.client('s3')

def lambda_handler(event, context):
    for record in event['Records']:
        bucket = record['s3']['bucket']['name']
        key = record['s3']['object']['key']

        obj = s3.get_object(Bucket=bucket, Key=key)
        reader = PdfReader(obj['Body'])

        text = ""
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted

        print("Resume text extracted:")
        print(text[:500])

    return {
        'statusCode': 200,
        'body': 'Resume processed successfully'
    }
