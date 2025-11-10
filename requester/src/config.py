import os
from dotenv import load_dotenv

load_dotenv()


IMPERSONATE = os.getenv('IMPERSONATE', 'chrome')
GRPC_PORT = int(os.getenv('GRPC_PORT', 50051))
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
MAX_WORKERS = int(os.getenv('MAX_WORKERS', 10))
REQUEST_TIMEOUT = int(os.getenv('REQUEST_TIMEOUT', 30))
