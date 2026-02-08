from fastapi import APIRouter
from app.database import supabase

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/")
def dashboard_summary():
    purchases = supabase.table("purchases").select("quantity").execute().data
    transfers_in = supabase.table("transfers").select("quantity").execute().data
    assignments = supabase.table("assignments").select("quantity").execute().data

    total_purchased = sum(p["quantity"] for p in purchases)
    total_transferred = sum(t["quantity"] for t in transfers_in)
    total_assigned = sum(a["quantity"] for a in assignments)

    net_movement = total_purchased + total_transferred - total_assigned

    return {
        "total_purchased": total_purchased,
        "total_transferred": total_transferred,
        "total_assigned": total_assigned,
        "net_movement": net_movement
    }
