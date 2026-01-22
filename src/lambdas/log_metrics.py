import json
import boto3
from datetime import datetime
from decimal import Decimal

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('pipeline-metrics')

def lambda_handler(event, context):
    """
    Logs pipeline execution metrics to DynamoDB
    """
    try:
        # Generate unique run ID
        run_id = datetime.utcnow().strftime('%Y%m%d-%H%M%S-%f')
        
        # Convert rows_processed to Decimal for DynamoDB
        rows_processed = event.get('rows_processed', 0)
        if isinstance(rows_processed, float):
            rows_processed = Decimal(str(rows_processed))
        elif isinstance(rows_processed, int):
            rows_processed = Decimal(rows_processed)
        
        # Store metrics
        table.put_item(
            Item={
                'run_id': run_id,
                'timestamp': datetime.utcnow().isoformat(),
                'source_bucket': event.get('processed_bucket', 'N/A'),
                'source_key': event.get('processed_key', 'N/A'),
                'rows_processed': rows_processed,
                'status': event.get('transformation_status', 'UNKNOWN')
            }
        )
        
        print(f"✅ Metrics logged: {run_id} - {rows_processed} rows")
        
        return {
            'statusCode': 200,
            'run_id': run_id,
            'message': 'Metrics logged successfully'
        }
        
    except Exception as e:
        print(f"❌ Error logging metrics: {str(e)}")
        return {
            'statusCode': 500,
            'error': str(e)
        }

