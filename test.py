from fastapi import FastAPI
from sqlmodel import Session , select
from contextlib import asynccontextmanager
from database import create_db_and_tables, engine

from models import Drink, Payment, Order

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)



@app.get("/")
async def root():
    return {"message": "Hello Maam/Sir! Welcome to Cafe Q."}


@app.get("/order/{id}")
async def read_order(id):
    with Session(engine) as session:
        print(id,'--------------------------------------------------------------')
        order_waow = session.get(Order, id)
        return {"message": order_waow}
    

@app.post("/order")
async def root(order  : Order):
    with Session(engine) as session:
        session.add(order)
        session.commit()
        session.refresh(order)

        return {"message": 'created order'}

@app.get("/drink/{id}")
async def read_drink(id):
    with Session(engine) as session:
        print(id,'--------------------------------------------------------------')
        order_waow = session.get(Drink, id)
        return {"message": order_waow}
    

@app.post("/drink")
async def root(drink  : Drink):
    with Session(engine) as session:
        session.add(drink)
        session.commit()
        session.refresh(drink)

        return {"message": 'created drink'}

@app.get("/payment/{id}")
async def read_order(id):
    with Session(engine) as session:
        print(id,'--------------------------------------------------------------')
        order_waow = session.get(Payment, id)
        return {"message": order_waow}
    

@app.post("/payment")
async def root(payment  : Payment):
    with Session(engine) as session:
        session.add(payment)
        session.commit()
        session.refresh(payment)

        return {"message": 'created payment'}