import os
import boto3
from botocore.config import Config


def create_s3_client(endpoint_url, access_key, secret_key):
    return boto3.client(
        's3',
        endpoint_url=endpoint_url,
        aws_access_key_id=access_key,
        aws_secret_access_key=secret_key,
        config=Config(signature_version='s3v4')
    )


def transfer_bucket():
    source_client = create_s3_client(
        endpoint_url=os.environ['SOURCE_ENDPOINT_URL'],
        access_key=os.environ['SOURCE_ACCESS_KEY'],
        secret_key=os.environ['SOURCE_SECRET_KEY']
    )
    source_bucket = os.environ['SOURCE_BUCKET_NAME']

    dest_client = create_s3_client(
        endpoint_url=os.environ['DEST_ENDPOINT_URL'],
        access_key=os.environ['DEST_ACCESS_KEY'],
        secret_key=os.environ['DEST_SECRET_KEY']
    )
    dest_bucket = os.environ['DEST_BUCKET_NAME']

    paginator = source_client.get_paginator('list_objects_v2')
    page_iterator = paginator.paginate(Bucket=source_bucket)

    total_transferred = 0

    for page in page_iterator:
        if 'Contents' not in page:
            continue

        for obj in page['Contents']:
            key = obj['Key']
            print(f"Transferring: {key}")

            response = source_client.get_object(Bucket=source_bucket, Key=key)
            body = response['Body'].read()

            dest_client.put_object(Bucket=dest_bucket, Key=key, Body=body)
            total_transferred += 1

    print(f"Transfer complete. {total_transferred} objects transferred.")


def main():
    transfer_bucket()


if __name__ == "__main__":
    main()
