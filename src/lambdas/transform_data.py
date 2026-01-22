import json
import boto3
import pandas as pd
from io import BytesIO

s3_client = boto3.client('s3')

def lambda_handler(event, context):
    """
    Transforms CSV to Parquet format
    Cleans data and stores in processed bucket
    """
    try:
        source_bucket = event['bucket']
        source_key = event['key']
        
        # Derive processed bucket name
        processed_bucket = "data-pipeline-processed-jp-2026"
        processed_key = source_key.replace('input/', 'output/').replace('.csv', '.parquet')
        
        # Read source data
        response = s3_client.get_object(Bucket=source_bucket, Key=source_key)
        df = pd.read_csv(BytesIO(response['Body'].read()))
        
        # Data transformations
        df = df.dropna()  # Remove null rows
        df = df.drop_duplicates()  # Remove duplicates
        
        # Convert to Parquet
        parquet_buffer = BytesIO()
        df.to_parquet(parquet_buffer, index=False)
        parquet_buffer.seek(0)
        
        # Upload to S3
        s3_client.put_object(
            Bucket=processed_bucket,
            Key=processed_key,
            Body=parquet_buffer.getvalue()
        )
        
        return {
            'statusCode': 200,
            'processed_bucket': processed_bucket,
            'processed_key': processed_key,
            'rows_processed': len(df),
            'transformation_status': 'SUCCESS'
        }
        
    except Exception as e:
        return {
            'statusCode': 500,
            'error': str(e),
            'transformation_status': 'FAILED'
        }
