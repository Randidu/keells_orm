from fastapi import FastAPI
from invoices_router import router as invoices_router
from user_routes import router as user_router

app =FastAPI(title="CClarke ORM implementation with DB Agent")


app.include_router(user_router)
app.include_router(invoices_router)
