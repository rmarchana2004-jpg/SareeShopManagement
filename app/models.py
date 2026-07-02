from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class Inventory(Base):
    __tablename__ = "inventory"

    id = Column(Integer, primary_key=True, index=True)

    product_id = Column(String, unique=True, index=True)
    product_name = Column(String)
    category = Column(String)
    brand = Column(String)
    color = Column(String)
    pattern = Column(String)
    purchase_price = Column(Float)
    selling_price = Column(Float)
    quantity = Column(Integer)
    supplier = Column(String)
    date_purchased = Column(String)


class Sales(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, index=True)

    product_id = Column(String)
    product_name = Column(String)
    quantity = Column(Integer)
    selling_price = Column(Float)
    total_amount = Column(Float)
    customer_name = Column(String)
    sale_date = Column(String)