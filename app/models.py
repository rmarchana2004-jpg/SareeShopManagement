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

    sale_date = Column(String)

    quantity = Column(Integer)

    actual_selling_price = Column(Float)

    discount_per_item = Column(Float)
    total_discount = Column(Float)

    profit_per_item = Column(Float)
    total_profit = Column(Float)

    remaining_stock = Column(Integer)