import boto3
import json
import argparse
import logging
from pathlib import Path
from typing import Dict, Optional
from dotenv import dotenv_values
from botocore.exceptions import ClientError

# Setup professional logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

class SecretMigrator:
    def __init__(self, region: str = "us-east-1"):
        self.client = boto3.client('secretsmanager', region_name=region)

    def load_env(self, path: str) -> Dict[str, Optional[str]]:
        """Safely loads .env and validates existence."""
        env_path = Path(path)
        if not env_path.exists():
            raise FileNotFoundError(f"Config file not found at {path}")
        
        config = dotenv_values(env_path)
        # Filter out empty values or comments
        return {k: v for k, v in config.items() if v is not None}

    def push_to_aws(self, secret_name: str, payload: dict, dry_run: bool = False):
        """Handles the upsert logic for AWS Secrets Manager."""
        if dry_run:
            logger.info(f"[DRY RUN] Would push {len(payload)} keys to '{secret_name}'")
            return

        json_payload = json.dumps(payload)
        
        try:
            logger.info(f"Attempting to create secret: {secret_name}")
            self.client.create_secret(
                Name=secret_name,
                SecretString=json_payload,
                Description="Managed via Automated Migration Tool"
            )
            logger.info("✅ Secret created successfully.")
            
        except ClientError as e:
            if e.response['Error']['Code'] == 'ResourceExistsException':
                logger.info("Secret exists. Updating value...")
                self.client.put_secret_value(SecretId=secret_name, SecretString=json_payload)
                logger.info("✅ Secret updated successfully.")
            else:
                logger.error(f"❌ AWS Error: {e}")

def main():
    parser = argparse.ArgumentParser(description="Professional .env to AWS Secrets Manager Migrator")
    parser.add_argument("--name", required=True, help="The name of the secret in AWS (e.g. prod/api/keys)")
    parser.add_argument("--env", default=".env", help="Path to local .env file")
    parser.add_argument("--region", default="us-east-1", help="AWS Region")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without pushing")

    args = parser.parse_args()
    migrator = SecretMigrator(region=args.region)

    try:
        secrets = migrator.load_env(args.env)
        if not secrets:
            logger.warning("No valid secrets found in file. Aborting.")
            return

        migrator.push_to_aws(args.name, secrets, dry_run=args.dry_run)
    except Exception as e:
        logger.error(f"Failed to migrate: {e}")

if __name__ == "__main__":
    main()