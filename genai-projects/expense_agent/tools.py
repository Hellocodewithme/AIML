"""Sample data and the read-only tools the agent can call. Money is stored in paise."""
import sqlite3

SAMPLE = [("2026-10-03", "Rent", 12000), ("2026-10-08", "Food", 3200.50),
          ("2026-10-19", "Travel", 1500), ("2026-11-03", "Rent", 12000),
          ("2026-11-10", "Food", 4100.25), ("2026-11-15", "Shopping", 5600),
          ("2026-11-22", "Travel", 900)]

db = sqlite3.connect(":memory:", check_same_thread=False)
db.execute("CREATE TABLE expenses(day TEXT, category TEXT, paise INTEGER)")
db.executemany("INSERT INTO expenses VALUES (?,?,?)",
               [(d, c, round(a * 100)) for d, c, a in SAMPLE])

def list_months() -> list[str]:
    """List the months (YYYY-MM) that have expense data."""
    return [r[0] for r in db.execute("SELECT DISTINCT substr(day,1,7) FROM expenses ORDER BY 1")]

def monthly_summary(month: str) -> dict:
    """Total and category-wise spending in rupees for one month.

    Args:
        month: Month in YYYY-MM format.
    """
    rows = db.execute("SELECT category, SUM(paise) FROM expenses WHERE substr(day,1,7)=? "
                      "GROUP BY category ORDER BY 2 DESC", (month,)).fetchall()
    return {"month": month, "total": sum(p for _, p in rows) / 100,
            "by_category": {c: p / 100 for c, p in rows}}

def compare_months(first: str, second: str) -> dict:
    """Change in spending (second minus first), overall and by category.

    Args:
        first: Earlier month, YYYY-MM.
        second: Later month, YYYY-MM.
    """
    a, b = monthly_summary(first), monthly_summary(second)
    if not a["by_category"] or not b["by_category"]:
        return {"error": "No data for one of these months."}
    names = set(a["by_category"]) | set(b["by_category"])
    return {"total_change": round(b["total"] - a["total"], 2),
            "category_change": {n: round(b["by_category"].get(n, 0) - a["by_category"].get(n, 0), 2)
                                for n in names}}
