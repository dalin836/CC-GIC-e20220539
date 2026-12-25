cat > lambda.py << 'EOF'
import boto3

s3 = boto3.client("s3")

def lambda_handler(event, context):
    obj = s3.get_object(Bucket="my-bucket-998653878389", Key="index.html")
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "text/html; charset=utf-8"},
        "body": obj["Body"].read().decode("utf-8"),
    }
EOF