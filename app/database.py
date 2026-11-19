from pathlib import Path
from sqlmodel import create_engine, Session, SQLModel

# 1. Спочатку незалежні моделі (у яких немає foreign_key на інші таблиці нашого проєкту)
from app.models.user import User
from app.models.city import City
from app.models.client import Client
from app.models.price import Price
from app.models.part import Part



# 2. Потім залежні моделі та проміжні таблиці
from app.models.car import Car
from app.models.master import Master
from app.models.warehouse import Warehouse
from app.models.service import Service
from app.models.links import ServiceClient, ServiceUser
from app.models.links import ServicePrice, WarehousePart
from app.models.order import Order
from app.models.check import Check
from app.models.review import Review



# Отримуємо шлях до папки, де лежить цей файл (database.py)
BASE_DIR = Path(__file__).resolve().parent

# Формуємо шлях до файлу бази даних прямо всередині нашої папки і називаємо його 
sqlite_file_name = BASE_DIR / "AutoServise_Core.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

# Створюємо движок підключення
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

# Функція для відкриття сесії (наш ключ до бази)
def get_session():
    with Session(engine) as session:
        yield session

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

if __name__ == "__main__":
    create_db_and_tables()
    print("База даних та таблиці успішно створені!")