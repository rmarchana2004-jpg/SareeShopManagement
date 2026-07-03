from sqlalchemy.orm import Session
from app import models

# =====================================================
# INVENTORY FUNCTIONS
# =====================================================

def add_inventory(db: Session, data):

    existing = db.query(models.Inventory).filter(
        models.Inventory.product_id == data["Product ID"]
    ).first()

    if existing:
        return

    item = models.Inventory(
        product_id=data["Product ID"],
        product_name=data["Product Name"],
        category=data["Category"],
        brand=data["Brand"],
        color=data["Color"],
        pattern=data["Pattern"],
        purchase_price=float(data["Purchase Price"]),
        selling_price=float(data["Selling Price"]),
        quantity=int(data["Quantity"]),
        supplier=data["Supplier"],
        date_purchased=str(data["Date Purchased"])
    )

    db.add(item)
    db.commit()


def get_inventory(db: Session):
    return db.query(models.Inventory).all()


def search_inventory(db: Session, keyword: str):

    return db.query(models.Inventory).filter(
        (models.Inventory.product_id.contains(keyword)) |
        (models.Inventory.product_name.contains(keyword)) |
        (models.Inventory.category.contains(keyword)) |
        (models.Inventory.brand.contains(keyword))
    ).all()


def get_product(db: Session, product_id: str):

    return db.query(models.Inventory).filter(
        models.Inventory.product_id == product_id
    ).first()


def update_product(db: Session, product_id: str, data):

    product = get_product(db, product_id)

    if product:

        product.product_name = data["product_name"]
        product.category = data["category"]
        product.brand = data["brand"]
        product.color = data["color"]
        product.pattern = data["pattern"]
        product.purchase_price = float(data["purchase_price"])
        product.selling_price = float(data["selling_price"])
        product.quantity = int(data["quantity"])
        product.supplier = data["supplier"]
        product.date_purchased = data["date_purchased"]

        db.commit()

    return product


def delete_product(db: Session, product_id: str):

    product = get_product(db, product_id)

    if product:
        db.delete(product)
        db.commit()


def get_low_stock(db: Session):

    return db.query(models.Inventory).filter(
        models.Inventory.quantity <= 5
    ).all()


# =====================================================
# SALES FUNCTIONS
# =====================================================

def add_sale(db: Session, data):

    product = get_product(db, data["product_id"])

    if product is None:
        return "Product Not Found"

    quantity = int(data["quantity"])

    if quantity > product.quantity:
        return "Insufficient Stock"

    actual_price = float(data["actual_selling_price"])

    purchase_price = product.purchase_price
    selling_price = product.selling_price

    discount_per_item = selling_price - actual_price
    total_discount = discount_per_item * quantity

    profit_per_item = actual_price - purchase_price
    total_profit = profit_per_item * quantity

    remaining_stock = product.quantity - quantity

    sale = models.Sales(
        product_id=product.product_id,
        product_name=product.product_name,
        sale_date=data["sale_date"],
        quantity=quantity,
        actual_selling_price=actual_price,
        discount_per_item=discount_per_item,
        total_discount=total_discount,
        profit_per_item=profit_per_item,
        total_profit=total_profit,
        remaining_stock=remaining_stock
    )

    db.add(sale)

    # Reduce stock
    product.quantity = remaining_stock

    db.commit()

    return "Success"


def get_sales(db: Session):

    return db.query(models.Sales).all()
from sqlalchemy import func


# ==========================================
# DASHBOARD FUNCTIONS
# ==========================================

def get_total_products(db: Session):
    return db.query(models.Inventory).count()


def get_total_sales(db: Session):
    return db.query(models.Sales).count()


def get_total_revenue(db: Session):
    revenue = db.query(
        func.sum(
            models.Sales.actual_selling_price * models.Sales.quantity
        )
    ).scalar()

    return revenue or 0


def get_total_profit(db: Session):
    profit = db.query(
        func.sum(models.Sales.total_profit)
    ).scalar()

    return profit or 0


def get_low_stock_count(db: Session):
    return db.query(models.Inventory).filter(
        models.Inventory.quantity <= 5
    ).count()


def get_top_selling_product(db: Session):

    result = db.query(

        models.Sales.product_name,

        func.sum(models.Sales.quantity).label("qty")

    ).group_by(

        models.Sales.product_name

    ).order_by(

        func.sum(models.Sales.quantity).desc()

    ).first()

    return result