from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

import matplotlib.pyplot as plt

from app.database import get_db
from app import crud

router = APIRouter()


@router.get("/analytics")
def analytics(db: Session = Depends(get_db)):

    sales = crud.get_sales(db)

    products = []
    quantities = []

    for sale in sales:
        products.append(sale.product_name)
        quantities.append(sale.quantity)

    if len(products) == 0:
        products = ["No Sales"]
        quantities = [0]

    plt.figure(figsize=(8,5))
    plt.bar(products, quantities)
    plt.title("Sales by Product")
    plt.xlabel("Product")
    plt.ylabel("Quantity Sold")

    plt.tight_layout()

    plt.savefig("static/css/sales_chart.png")
    plt.close()

    return FileResponse("static/css/sales_chart.png")