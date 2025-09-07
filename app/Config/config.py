# app/Config/config.py
import os
from dotenv import load_dotenv

# Cargar variables del archivo .env
load_dotenv()

AWS_REGION = os.getenv("AWS_REGION", "us-east-2")
AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
DDB_TABLE = os.getenv("DDB_TABLE", "event_t")
