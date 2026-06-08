import json
import boto3

sns = boto3.client('sns')

TOPIC_ARN = 'arn:aws:sns:ap-south-1:797701271232:FileUploadNotification'

def lambda_handler(event, context):

    bucket = event['Records'][0]['s3']['bucket']['name']
    file_name = event['Records'][0]['s3']['object']['key']

    message = f"""
New File Uploaded

Bucket Name: {bucket}
File Name: {file_name}
"""

    sns.publish(
        TopicArn=TOPIC_ARN,
        Subject='S3 File Upload Alert',
        Message=message
    )

    return {
        'statusCode': 200,
        'body': json.dumps('Notification Sent')
    }