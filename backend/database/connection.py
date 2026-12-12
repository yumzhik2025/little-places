from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parents[1]

load_dotenv(BASE_DIR / ".env")

database_url = os.getenv("database_url")

if database_url is None:
    raise ValueError("Не удалось найти database_url в файле .env")

engine = create_engine(database_url)

SessionLocal = sessionmaker(bind=engine)

try:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
        print("Успешное подключение к PostgreSQL!")

except Exception as error:
    print("Ошибка подключения:")
    print(error)