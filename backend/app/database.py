from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
import os
from dotenv import load_dotenv

load_dotenv()

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "customer")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "customer")

_client: MongoClient | None = None


def get_client() -> MongoClient:
    global _client
    if _client is None:
        _client = MongoClient(MONGODB_URL, serverSelectionTimeoutMS=5000)
        try:
            _client.admin.command("ping")
        except ConnectionFailure as exc:
            raise ConnectionFailure(
                f"Failed to connect to MongoDB at {MONGODB_URL}"
            ) from exc
    return _client


def get_collection():
    client = get_client()
    return client[DATABASE_NAME][COLLECTION_NAME]
