from dotenv import load_dotenv
from sqlalchemy import create_engine, text
import os

load_dotenv("../.env")
engine = create_engine(os.getenv("database_url"))


try:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
        print("Успешное подключение к PostgreSQL!")

except Exception as error:
    print("Ошибка подключения:")
    print(error)