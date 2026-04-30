import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    CTR_THRESHOLD = float(os.getenv("CTR_THRESHOLD", 15.0))
    RETENTION_THRESHOLD = float(os.getenv("RETENTION_THRESHOLD", 40.0))
