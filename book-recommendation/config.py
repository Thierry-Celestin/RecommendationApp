"""Connection settings, read from environment variables (see .env.example)."""
import os

from dotenv import load_dotenv

load_dotenv()


def _required(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing environment variable: {name}. Copy .env.example to .env and fill it in.")
    return value


MONGO_URI = _required("MONGO_URI")

REDIS_HOST = _required("REDIS_HOST")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
REDIS_USERNAME = os.getenv("REDIS_USERNAME", "default")
REDIS_PASSWORD = _required("REDIS_PASSWORD")

NEO4J_URI = _required("NEO4J_URI")
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME", "neo4j")
NEO4J_PASSWORD = _required("NEO4J_PASSWORD")
