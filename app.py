from sqlmodel import Session , select

from database import create_db_and_tables, engine
from models import Order, Drink, Payment



def main():
    create_db_and_tables()
    from sqlmodel import Session
    drink1 = Drink(drink_name="Spanish Latte",price=200,iced="iced")
    drink2 = Drink(drink_name="Caramel Macchiato",price=130,iced="iced")
    drink3 = Drink(drink_name="Americano",price=100,iced="hot",addon="espresso")
    
    payment1 = Payment(paymentid=101,payment_method="QR",location="CDO City",bank="Gotyme",receiver="Cafe Q")
    payment2 = Payment(paymentid=102,payment_method="Cash",location="CDO City",receiver="Cafe Q")
    payment3 = Payment(paymentid=103,payment_method="Card",location="CDO City",bank="BPI",receiver="Cafe Q")
    
    order1 = Order(orderid=11,name="Kirsten",dine_in="dine in",drinkid=1, paymentid=101)
    order2 = Order(orderid=12,name="Ken",dine_in="dine in",drinkid=2, paymentid=102)
    order3 = Order(orderid=13,name="Yuki",dine_in="take out",drinkid=1, paymentid=102)
    
    with Session(engine) as session:
        session.add(drink1)
        session.add(drink2)
        session.add(drink3)
    
        session.add(payment1)
        session.add(payment2)
        session.add(payment3)
    
        session.add(order1)
        session.add(order2)
        session.add(order3)
    
        session.commit()


if __name__ == "__main__":
    main()