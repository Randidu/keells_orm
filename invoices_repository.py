from typing import Sequence
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from api_models import  InvoicesCreate
from models import Invoices


class InvoicesRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, invoice_create: InvoicesCreate) -> Invoices:
        invoice = Invoices(
            amount=invoice_create.amount,
            user_id=invoice_create.user_id,
            description=invoice_create.description
        )
        self.db.add(invoice)
        await self.db.commit()
        await self.db.refresh(invoice)
        return invoice

    async def get_invoice_by_id(self, invoice_id: int) -> Invoices | None:
        query = select(Invoices).where(Invoices.id == invoice_id)
        result = await self.db.execute(query)
        return result.scalars().first()

    async def all_invoices(self, skip: int = 0, limit: int = 20) -> Sequence[Invoices]:
        query = select(Invoices).offset(skip).limit(limit)
        result = await self.db.execute(query)
        return result.scalars().all()

    async def delete_invoice(self, invoice_id: int) -> Invoices | None:
        query = select(Invoices).where(Invoices.id == invoice_id)
        result = await self.db.execute(query)
        invoice = result.scalars().first()

        if invoice is None:
            return None

        await self.db.delete(invoice)
        await self.db.commit()
        return invoice

    async def update_invoice(self, invoice_id: int, invoice_update: InvoicesCreate) -> Invoices | None:
        query = select(Invoices).where(Invoices.id == invoice_id)
        result = await self.db.execute(query)
        invoice = result.scalars().first()

        if invoice is None:
            return None

        update_data = invoice_update.model_dump(exclude_unset=True)
        for key, val in update_data.items():
            setattr(invoice, key, val)

        await self.db.commit()
        await self.db.refresh(invoice)
        return invoice

