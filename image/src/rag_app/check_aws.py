import boto3
import os

def check_resources():
    region = os.environ.get("AWS_REGION", "eu-west-2")
    table_name = os.environ.get("TABLE_NAME", "Not Set")
    
    print(f"--- 🔍 AWS Debug Check ---")
    print(f"Target Region: {region}")
    print(f"Target Table:  {table_name}")
    
    # Check DynamoDB
    db = boto3.client("dynamodb", region_name=region)
    try:
        tables = db.list_tables()["TableNames"]
        print(f"✅ Connection Successful!")
        print(f"Available Tables in {region}: {tables}")
        
        if table_name in tables:
            print(f"✔️ Found your table: {table_name}")
        else:
            print(f"❌ Table '{table_name}' NOT FOUND in this region.")
            
    except Exception as e:
        print(f"❌ Error connecting to DynamoDB: {e}")

if __name__ == "__main__":
    check_resources()