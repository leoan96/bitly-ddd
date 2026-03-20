import asyncio

from services.shared.infrastructure.db.dynamodb.dynamodb import get_dynamodb_client


async def create_urls_table_if_not_exists() -> None:
    async with get_dynamodb_client() as client:
        try:
            await asyncio.to_thread(lambda: client.create_table(
                TableName="urls",
                KeySchema=[{"AttributeName": "short_code", "KeyType": "HASH"}],
                AttributeDefinitions=[
                    {"AttributeName": "short_code", "AttributeType": "S"}
                ],
                BillingMode="PAY_PER_REQUEST",
            ))
            print("DynamoDB 'urls' table created.")
        except client.exceptions.ResourceInUseException:
            print("DynamoDB 'urls' table already exists.")
