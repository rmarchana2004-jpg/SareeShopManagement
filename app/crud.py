from sqlalchemy.orm import Session
from app import models


# --------------------------
# INVENTORY FUNCTIONS
# --------------------------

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
        purchase_price=data["Purchase Price"],
        selling_price=data["Selling Price"],
        quantity=data["Quantity"],
        supplier=data["Supplier"],
        date_purchased=data["Date Purchased"]
    )

    db.add(item)
    db.commit()


def get_inventory(db: Session):
    return db.query(models.Inventory).all()



# --------------------------
# SALES FUNCTIONS
# --------------------------

def add_sale(db: Session, data):

    product = db.query(models.Inventory).filter(
        models.Inventory.product_id == data["Product ID"]
    ).first()

    if product is None:
        return "Product Not Found"

    if product.quantity < data["Quantity"]:
        return "Insufficient Stock"

    total = data["Quantity"] * data["Selling Price"]

    sale = models.Sales(
        product_id=data["Product ID"],
        product_name=product.product_name,
        quantity=data["Quantity"],
        selling_price=data["Selling Price"],
        total_amount=total,
        customer_name=data["Customer Name"],
        sale_date=data["Sale Date"]
    )

    db.add(sale)

    # Reduce inventory stock
    product.quantity -= data["Quantity"]

    db.commit()

    return "Success"


def get_sales(db: Session):
    return db.query(models.Sales).all()
def get_sales(db: Session):
    return db.query(models.Sales).all()


def search_inventory(db: Session, keyword: str):

    return db.query(models.Inventory).filter(
        (models.Inventory.product_id.contains(keyword)) |
        (models.Inventory.product_name.contains(keyword)) |
        (models.Inventory.category.contains(keyword)) |
        (models.Inventory.brand.contains(keyword))
    ).all()
# --------------------------
# EDIT INVENTORY
# --------------------------

def get_product(db: Session, product_id: str):
    return db.query(models.Inventory).filter(
        models.Inventory.product_id == product_id
    ).first()


def update_product(db: Session, product_id: str, data):

    product = db.query(models.Inventory).filter(
        models.Inventory.product_id == product_id
    ).first()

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
# --------------------------
# DELETE INVENTORY
# --------------------------

def delete_product(db: Session, product_id: str):

    product = db.query(models.Inventory).filter(
        models.Inventory.product_id == product_id
    ).first()

    if product:
        db.delete(product)
        db.commit()
# --------------------------
# LOW STOCK
# --------------------------

def get_low_stock(db: Session):
    return db.query(models.Inventory).filter(
        models.Inventory.quantity <= 5
    ).all()