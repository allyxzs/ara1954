"""Menu-engineering core: popularity x margin quadrants (stars, plowhorses,
puzzles, dogs) from price, ingredient cost and units sold.

Classification uses the menu's own medians. All money values are estimates
typed by the owner; labor, rent and taxes are not modeled.
"""
import statistics

ACTIONS = {
    "star": "protect_and_promote",
    "plowhorse": "raise_margin_gently",
    "puzzle": "promote_or_reposition",
    "dog": "rework_or_remove",
}


def analyze(data):
    if not isinstance(data, dict) or not isinstance(data.get("dishes"), list):
        raise ValueError("input must be an object with a dishes list")
    dishes = data["dishes"]
    if not (2 <= len(dishes) <= 80):
        raise ValueError("dishes must contain 2 to 80 entries")
    rows = []
    for d in dishes:
        if not isinstance(d, dict):
            raise ValueError("each dish must be an object")
        name, price, cost, sold = d.get("name"), d.get("price"), d.get("cost"), d.get("sold")
        if not isinstance(name, str) or not name:
            raise ValueError("each dish needs a name")
        for field, v, hi in (("price", price, 10000), ("cost", cost, 10000), ("sold", sold, 1000000)):
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not (0 <= v <= hi):
                raise ValueError(f"{field} must be a number between 0 and {hi}")
        if price <= 0:
            raise ValueError("price must be > 0")
        margin = round(price - cost, 2)
        rows.append({
            "name": name, "price": round(price, 2), "cost": round(cost, 2),
            "margin": margin, "food_cost_pct": round(100 * cost / price, 2),
            "sold": sold, "revenue": round(price * sold, 2),
            "contribution": round(margin * sold, 2),
        })
    med_margin = statistics.median(r["margin"] for r in rows)
    med_sold = statistics.median(r["sold"] for r in rows)
    total_sold = sum(r["sold"] for r in rows) or 1
    counts = {"star": 0, "plowhorse": 0, "puzzle": 0, "dog": 0}
    for r in rows:
        popular, profitable = r["sold"] >= med_sold, r["margin"] >= med_margin
        r["class"] = ("star" if popular and profitable else
                      "plowhorse" if popular else
                      "puzzle" if profitable else "dog")
        r["action"] = ACTIONS[r["class"]]
        r["popularity_pct"] = round(100 * r["sold"] / total_sold, 2)
        counts[r["class"]] += 1
    rows.sort(key=lambda r: -r["contribution"])
    revenue = round(sum(r["revenue"] for r in rows), 2)
    contribution = round(sum(r["contribution"] for r in rows), 2)
    warnings = []
    if counts["dog"] >= max(2, len(rows) // 3):
        warnings.append("many_dogs")
    if counts["star"] == 0:
        warnings.append("no_stars")
    if any(r["margin"] < 0 for r in rows):
        warnings.append("negative_margin")
    return {
        "dishes": rows, "median_margin": round(med_margin, 2),
        "median_sold": med_sold, "counts": counts,
        "total_revenue": revenue, "total_contribution": contribution,
        "avg_food_cost_pct": round(100 * (revenue - contribution) / revenue, 2) if revenue else 0,
        "warnings": warnings,
    }


DEMO_INPUT = {"dishes": [
    {"name": "Moqueca de peixe", "price": 89, "cost": 34, "sold": 210},
    {"name": "Feijoada completa", "price": 64, "cost": 22, "sold": 340},
    {"name": "Risoto de cogumelos", "price": 72, "cost": 26, "sold": 95},
    {"name": "Frango grelhado", "price": 48, "cost": 21, "sold": 300},
    {"name": "Salmão com maracujá", "price": 98, "cost": 52, "sold": 80},
    {"name": "Escondidinho de carne seca", "price": 58, "cost": 24, "sold": 260},
    {"name": "Salada caesar", "price": 42, "cost": 15, "sold": 150},
    {"name": "Petit gâteau", "price": 36, "cost": 11, "sold": 190},
]}


def demo():
    return analyze({"dishes": [dict(d) for d in DEMO_INPUT["dishes"]]})
