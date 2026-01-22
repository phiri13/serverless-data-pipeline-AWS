import json
import boto3
import pandas as pd
from io import BytesIO

s3_client = boto3.client('s3')

def lambda_handler(event, context):
    """
    Validates incoming data from S3
    Returns metadata about the dataset
    """
    try:
        bucket = event['bucket']
        key = event['key']
        
        # Download file from S3
        response = s3_client.get_object(Bucket=bucket, Key=key)
        
        # Read CSV
        df = pd.read_csv(BytesIO(response['Body'].read()))
        
        # Validation checks
        if df.empty:
            raise ValueError("Dataset is empty")
        
        if df.isnull().all().any():
            raise ValueError("Dataset contains columns with all null values")
        
        # Return metadata
        return {
            'statusCode': 200,
            'bucket': bucket,
            'key': key,
            'row_count': len(df),
            'column_count': len(df.columns),
            'columns': list(df.columns),
            'validation_status': 'PASSED'
        }
        
    except Exception as e:
        return {
            'statusCode': 500,
            'error': str(e),
            'validation_status': 'FAILED'
        }


