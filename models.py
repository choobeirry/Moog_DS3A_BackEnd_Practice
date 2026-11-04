from sqlmodel import Field , SQLModel

class Drink(SQLModel, table=True):
    drinkid: int | None = Field(default=None, primary_key=True)
    drink_name: str
    price: int
    iced: str
    addon: str | None=None

class Payment(SQLModel, table=True):
    paymentid: int | None = Field(default=None,primary_key=True)
    payment_method: str
    location: str
    bank: str | None=None
    receiver: str

class Order(SQLModel, table=True):
    orderid: int | None = Field(default=None, primary_key=True)
    name: str
    dine_in: str
    drinkid: int | None = Field(default=None, foreign_key="drink.drinkid")
    paymentid: int | None =Field(default=None,foreign_key="payment.paymentid")

