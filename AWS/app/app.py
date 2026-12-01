import os
import boto3
from botocore.exceptions import ClientError
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="WBL AWS Cloud Integration API")

# Configuration from environment (supports LocalStack or real AWS IAM Role)
AWS_REGION = os.getenv("AWS_DEFAULT_REGION", "us-east-1")
ENDPOINT_URL = os.getenv("AWS_ENDPOINT_URL", None)
BUCKET_NAME = os.getenv("S3_BUCKET_NAME", "wbl-cloud-workshop-bucket")

# Initialize Boto3 client
# When running on EC2 with an IAM Role, credentials resolve automatically from instance metadata.
s3_client = boto3.client(
    "s3",
    region_name=AWS_REGION,
    endpoint_url=ENDPOINT_URL
)

class DocumentPayload(BaseModel):
    filename: str
    content: str

@app.get("/")
def root():
    return {
        "service": "WBL AWS Cloud Integration Service",
        "story_anchor": "The Rented Workshop",
        "status": "online",
        "bucket": BUCKET_NAME
    }

@app.get("/health")
def health_check():
    """Endpoint for ALB / Kubernetes health checks."""
    return {
        "status": "healthy",
        "cloud_mode": "LocalStack" if ENDPOINT_URL else "AWS Production"
    }

@app.post("/api/upload", status_code=201)
def upload_document(payload: DocumentPayload):
    """Uploads a document to S3 using IAM credentials."""
    try:
        s3_client.put_object(
            Bucket=BUCKET_NAME,
            Key=payload.filename,
            Body=payload.content.encode("utf-8"),
            ContentType="text/plain"
        )
        return {
            "message": "Document stored in S3 successfully",
            "bucket": BUCKET_NAME,
            "filename": payload.filename
        }
    except ClientError as e:
        error_code = e.response.get("Error", {}).get("Code", "Unknown")
        error_msg = e.response.get("Error", {}).get("Message", str(e))
        raise HTTPException(
            status_code=403 if "AccessDenied" in error_code else 500,
            detail=f"AWS S3 Error [{error_code}]: {error_msg}"
        )

@app.get("/api/documents")
def list_documents():
    """Lists documents stored in the S3 bucket."""
    try:
        response = s3_client.list_objects_v2(Bucket=BUCKET_NAME)
        contents = response.get("Contents", [])
        files = [
            {"key": item["Key"], "size_bytes": item["Size"], "last_modified": str(item["LastModified"])}
            for item in contents
        ]
        return {
            "bucket": BUCKET_NAME,
            "count": len(files),
            "documents": files
        }
    except ClientError as e:
        error_code = e.response.get("Error", {}).get("Code", "Unknown")
        raise HTTPException(
            status_code=500,
            detail=f"AWS S3 Listing Error [{error_code}]"
        )

@app.get("/api/documents/{filename}")
def get_document(filename: str):
    """Retrieves document contents from S3."""
    try:
        response = s3_client.get_object(Bucket=BUCKET_NAME, Key=filename)
        body = response["Body"].read().decode("utf-8")
        return {
            "filename": filename,
            "content": body
        }
    except ClientError as e:
        error_code = e.response.get("Error", {}).get("Code", "Unknown")
        if error_code == "NoSuchKey":
            raise HTTPException(status_code=404, detail="Document not found in S3")
        raise HTTPException(status_code=500, detail=f"AWS S3 Read Error [{error_code}]")
