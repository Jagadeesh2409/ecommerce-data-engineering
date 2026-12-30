from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Numeric,
    ForeignKey
)

from sqlalchemy.orm import declarative_base


Base = declarative_base()


class Category(Base):

    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)

    category_name = Column(String(255))

    category_description = Column(String(1000))

    average_price = Column(Numeric(12, 2))


class Customer(Base):

    __tablename__ = "customers"

    id = Column(Integer, primary_key=True)

    full_name = Column(String(255))

    email = Column(String(255))

    registration_date = Column(DateTime)

    city = Column(String(255))


class Product(Base):

    __tablename__ = "products"

    id = Column(Integer, primary_key=True)

    product_name = Column(String(255))

    category_id = Column(
        Integer,
        ForeignKey("categories.id"),
        nullable=False
    )

    price = Column(Numeric(12, 2))

    stock_quantity = Column(Integer)

    rating = Column(Integer)


class Order(Base):

    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)

    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=False
    )

    order_date = Column(DateTime)

    total_amount = Column(Numeric(12, 2), nullable=False)

    quantity = Column(Integer)

    discount_amount = Column(Numeric(12, 2))


class Payment(Base):

    __tablename__ = "payments"

    id = Column(Integer, primary_key=True)

    order_id = Column(
        Integer,
        ForeignKey("orders.id"),
        nullable=False
    )

    payment_method = Column(String(100))

    payment_date = Column(DateTime)

    transaction_fee = Column(Numeric(12, 2))