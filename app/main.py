from fastapi import FastAPI
from app.routers import purchases, transfers, assignments, dashboard

app = FastAPI(title="Military Asset Backend")

app.include_router(purchases.router)
app.include_router(transfers.router)
app.include_router(assignments.router)
app.include_router(dashboard.router)


@app.get("/")
def health():
    return {"status": "Backend running"}
