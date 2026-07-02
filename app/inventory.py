from fastapi import APIRouter, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud

router = APIRouter()

templates = Jinja2Templates(directory="templates")


# -----------------------------
# Inventory List + Search
# -----------------------------
@router.get("/inventory", response_class=HTMLResponse)
async def inventory(
    request: Request,
    keyword: str = "",
    db: Session = Depends(get_db)
):

    if keyword:
       items = crud.search_inventory(db, keyword)
    else:
       items = crud.get_inventory(db)

    low_stock = crud.get_low_stock(db)
    return templates.TemplateResponse(
        request=request,
        name="inventory.html",
        context={
            "request": request,
            "items": items,
            "keyword": keyword,
            "low_stock": low_stock
        }
    )


# -----------------------------
# Edit Product Page
# -----------------------------
@router.get("/edit/{product_id}", response_class=HTMLResponse)
async def edit_product(
    request: Request,
    product_id: str,
    db: Session = Depends(get_db)
):

    product = crud.get_product(db, product_id)

    return templates.TemplateResponse(
        request=request,
        name="edit_inventory.html",
        context={
            "request": request,
            "product": product
        }
    )


# -----------------------------
# Update Product
# -----------------------------
@router.post("/update/{product_id}")
async def update_product(
    product_id: str,
    request: Request,
    product_name: str = Form(...),
    category: str = Form(...),
    brand: str = Form(...),
    color: str = Form(...),
    pattern: str = Form(...),
    purchase_price: float = Form(...),
    selling_price: float = Form(...),
    quantity: int = Form(...),
    supplier: str = Form(...),
    date_purchased: str = Form(...),
    db: Session = Depends(get_db)
):

    data = {
        "product_name": product_name,
        "category": category,
        "brand": brand,
        "color": color,
        "pattern": pattern,
        "purchase_price": purchase_price,
        "selling_price": selling_price,
        "quantity": quantity,
        "supplier": supplier,
        "date_purchased": date_purchased
    }

    crud.update_product(db, product_id, data)

    return RedirectResponse(
        url="/inventory",
        status_code=303
    )
# -----------------------------
# Delete Product
# -----------------------------
@router.get("/delete/{product_id}")
async def delete_product(
    product_id: str,
    db: Session = Depends(get_db)
):

    crud.delete_product(db, product_id)

    return RedirectResponse(
        url="/inventory",
        status_code=303
    )