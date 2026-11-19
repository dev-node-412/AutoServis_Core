from sqlmodel import SQLModel, Field
from typing import Optional







class ServiceClient(SQLModel, table=True):
    service_id: Optional[int] = Field(default=None, foreign_key='services.id', primary_key=True)
    client_id: Optional[int] = Field(default=None, foreign_key='clients.id', primary_key=True)


class ServicePrice(SQLModel, table=True):
    service_id: Optional[int] = Field(default=None, foreign_key='services.id', primary_key=True)
    price_id: Optional[int] = Field(default=None, foreign_key='prices.id', primary_key=True)


class ServiceUser(SQLModel, table=True):
    service_id: Optional[int] = Field(default=None, foreign_key='services.id', primary_key=True)
    user_id: Optional[int] = Field(default=None, foreign_key='users.id', primary_key=True)


class WarehousePart(SQLModel, table=True):
    warehouse_id: Optional[int] = Field(default=None, foreign_key='warehouses.id', primary_key=True)
    part_id: Optional[int] = Field(default=None, foreign_key='parts.id', primary_key=True)



