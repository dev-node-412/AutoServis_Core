from fastapi import FastAPI
from app.database import create_db_and_tables
from contextlib import asynccontextmanager
from app.routers import (auth, cars, check, city, clients, 
        master, order, part, price, review, services, 
        users, warehouses)




@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield 


app = FastAPI(title='Auto Servis Core API', lifespan=lifespan)


@app.get('/')
def read_root():
    return {'Повідомлення': 'Вітаємо в Auto Servise Core'}



app.include_router(auth.router)

app.include_router(users.router, prefix='/users', tags=['Users'])
app.include_router(cars.router, prefix='/cars', tags=['Cars'])
app.include_router(check.router, prefix='/check', tags=['Check'])
app.include_router(city.router, prefix='/city', tags=['City'])
app.include_router(clients.router, prefix='/clients', tags=['Clients'])
app.include_router(master.router, prefix='/master', tags=['Master'])
app.include_router(order.router, prefix='/order', tags=['Order'])
app.include_router(part.router, prefix='/part', tags=['Part'])
app.include_router(price.router, prefix='/price', tags=['Price'])
app.include_router(review.router, prefix='/review', tags=['Review'])
app.include_router(services.router, prefix='/services', tags=['Services'])
app.include_router(warehouses.router, prefix='/warehouses', tags=['Warehouses'])



