"""
Wednesday: The Rented Workshop - Cloud Storage Layer
Integrates with AWS S3 for long-term receipt and telemetry storage, with local disk backup.
"""
import os
import json
import logging
from typing import Dict, Any
from app.config import settings

logger = logging.getLogger("bistro.storage")

class StorageService:
    def __init__(self):
        self._s3_client = None
        self._s3_available = False
        self._local_archive_dir = os.path.join(os.getcwd(), "data", "receipts")
        os.makedirs(self._local_archive_dir, exist_ok=True)
        self._init_s3()

    def _init_s3(self):
        try:
            import boto3
            from botocore.config import Config
            config = Config(connect_timeout=1, read_timeout=1, retries={'max_attempts': 1})
            s3 = boto3.client('s3', region_name=settings.AWS_REGION, config=config)
            # Lightweight check
            self._s3_client = s3
            self._s3_available = True
            logger.info(f"S3 Client initialized for region {settings.AWS_REGION}")
        except Exception as e:
            self._s3_available = False
            self._s3_client = None
            logger.info(f"AWS S3 not configured ({e}). Using local persistent archive.")

    def archive_order_receipt(self, order_id: str, order_data: Dict[str, Any]) -> str:
        """Stores order receipt to AWS S3 or local disk archive."""
        file_name = f"receipt_{order_id}.json"
        
        # Always write local receipt copy
        local_path = os.path.join(self._local_archive_dir, file_name)
        with open(local_path, "w", encoding="utf-8") as f:
            json.dump(order_data, f, indent=2)

        # Upload to S3 if configured
        if self._s3_available and self._s3_client:
            try:
                self._s3_client.put_object(
                    Bucket=settings.S3_BUCKET_NAME,
                    Key=f"orders/{file_name}",
                    Body=json.dumps(order_data),
                    ContentType="application/json"
                )
                return f"s3://{settings.S3_BUCKET_NAME}/orders/{file_name}"
            except Exception as e:
                logger.warning(f"S3 upload failed: {e}. Local fallback preserved at {local_path}")
        
        return f"file://{local_path}"

    def health_check(self) -> dict:
        return {
            "type": "aws_s3" if self._s3_available else "local_disk_archive",
            "ready": True,
            "bucket": settings.S3_BUCKET_NAME if self._s3_available else "local_store"
        }


storage_service = StorageService()
