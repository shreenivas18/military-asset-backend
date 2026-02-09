from fastapi import APIRouter, Query
from app.database import supabase

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/")
def dashboard_summary(
    base_name: str | None = Query(default=None),
    asset_name: str | None = Query(default=None),
    from_date: str | None = Query(default=None),
    to_date: str | None = Query(default=None),
):
    def apply_filters(rows):
        filtered = []
        for r in rows:
            if base_name and base_name not in r.get("base_name", ""):
                continue
            if asset_name and asset_name not in r.get("asset_name", ""):
                continue
            if from_date and r["date"] < from_date:
                continue
            if to_date and r["date"] > to_date:
                continue
            filtered.append(r)
        return filtered

    purchases = supabase.table("purchases_view").select("*").execute().data
    transfers = supabase.table("transfers_view").select("*").execute().data
    assignments = supabase.table("assignments_view").select("*").execute().data

    purchases = apply_filters(purchases)
    transfers = apply_filters(transfers)
    assignments = apply_filters(assignments)

    total_purchased = sum(p["quantity"] for p in purchases)
    total_transferred = sum(t["quantity"] for t in transfers)
    total_assigned = sum(a["quantity"] for a in assignments)

    net_movement = total_purchased + total_transferred - total_assigned

    return {
        "filters": {
            "base_name": base_name,
            "asset_name": asset_name,
            "from_date": from_date,
            "to_date": to_date,
        },
        "total_purchased": total_purchased,
        "total_transferred": total_transferred,
        "total_assigned": total_assigned,
        "net_movement": net_movement,
    }
