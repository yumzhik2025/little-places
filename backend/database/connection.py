from dotenv import load_dotenv
from sqlalchemy import create_engine
import os

load_dotenv("backend/.env")
engine = create_engine(os.getenv("database_url"))