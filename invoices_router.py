from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from api_models import InvoicesCreate, InvoicesResponse, InvoicesUpdate
from database_config import get_db
from invoices_repository import InvoicesRepository

router = APIRouter(prefix="/invoices", tags=["invoices"])

@router.post("/", response_model=InvoicesResponse, status_code=status.HTTP_201_CREATED)
async def create_invoice(invoice_create: InvoicesCreate, db: AsyncSession = Depends(get_db)):
    invoice_repo = InvoicesRepository(db)
    invoice = await invoice_repo.create(invoice_create)
    return invoice

@router.get("/{invoice_id}", response_model=InvoicesResponse)
async def get_invoice_by_id(invoice_id: int, db: AsyncSession = Depends(get_db)):
    invoice_repo = InvoicesRepository(db)
    invoice = await invoice_repo.get_invoice_by_id(invoice_id)
    if not invoice:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invoice not found")
    return invoice

@router.get("/", response_model=list[InvoicesResponse])
async def get_all_invoices(skip: int = 0, limit: int = 20, db: AsyncSession = Depends(get_db)):
    invoice_repo = InvoicesRepository(db)
    invoices = await invoice_repo.all_invoices(skip=skip, limit=limit)
    return invoices

@router.put("/{invoice_id}", response_model=InvoicesResponse, status_code=status.HTTP_200_OK)
async def update_invoice(invoice_id: int, invoice_update: InvoicesUpdate, db: AsyncSession = Depends(get_db)):
    invoice_repo = InvoicesRepository(db)
    updated_invoice = await invoice_repo.update_invoice(invoice_id, invoice_update)
    if updated_invoice is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invoice not found")
    return updated_invoice

@router.delete("/{invoice_id}", status_code=status.HTTP_200_OK)
async def delete_invoice(invoice_id: int, db: AsyncSession = Depends(get_db)):
    invoice_repo = InvoicesRepository(db)
    deleted_invoice = await invoice_repo.delete_invoice(invoice_id)
    if not deleted_invoice:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invoice not found")
    return {"detail": "Invoice deleted successfully"}