from app.database import get_collection
from datetime import datetime, timedelta


def get_analytics_overview():
    coll = get_collection()
    total_customers = coll.count_documents({})

    status_pipeline = [
        {"$group": {"_id": "$status", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
    ]
    status_breakdown = {
        doc["_id"]: doc["count"] for doc in coll.aggregate(status_pipeline)
    }

    industry_pipeline = [
        {"$group": {"_id": "$industry", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
    ]
    industry_breakdown = {
        doc["_id"]: doc["count"] for doc in coll.aggregate(industry_pipeline)
    }

    deal_pipeline = [
        {"$group": {
            "_id": None,
            "total_deal_value": {"$sum": "$deal_value"},
            "average_deal_value": {"$avg": "$deal_value"},
            "min_deal_value": {"$min": "$deal_value"},
            "max_deal_value": {"$max": "$deal_value"},
        }}
    ]
    deal_stats = list(coll.aggregate(deal_pipeline))
    total_deal_value = deal_stats[0]["total_deal_value"] if deal_stats else 0
    average_deal_value = deal_stats[0]["average_deal_value"] if deal_stats else 0

    won_count = status_breakdown.get("Won", 0)
    conversion_rate = (won_count / total_customers * 100) if total_customers > 0 else 0

    thirty_days_ago = datetime.now() - timedelta(days=30)
    recently_contacted = coll.count_documents({
        "last_contact": {"$gte": thirty_days_ago.strftime("%Y-%m-%d %H:%M:%S")}
    })

    not_recently_contacted = total_customers - recently_contacted

    top_customers = list(
        coll.find({}, {"name": 1, "company": 1, "deal_value": 1, "status": 1, "_id": 0})
        .sort("deal_value", -1)
        .limit(5)
    )

    return {
        "total_customers": total_customers,
        "status_breakdown": status_breakdown,
        "industry_breakdown": industry_breakdown,
        "total_deal_value": round(total_deal_value, 2),
        "average_deal_value": round(average_deal_value, 2),
        "conversion_rate": round(conversion_rate, 2),
        "recently_contacted": recently_contacted,
        "not_recently_contacted": not_recently_contacted,
        "top_customers": top_customers,
    }


def get_priorities():
    coll = get_collection()
    from datetime import datetime

    customers = list(coll.find())

    scored = []
    for cust in customers:
        score = 0
        reasons = []

        deal = cust.get("deal_value") or 0
        score += (deal / 999335) * 40
        reasons.append(f"High deal value (${deal:,.0f})" if deal > 700000 else f"Deal value ${deal:,.0f}")

        status = cust.get("status", "")
        status_scores = {
            "Won": 25,
            "Negotiation": 22,
            "Qualified": 18,
            "Contacted": 12,
            "Lead": 8,
            "Lost": 0,
        }
        s_score = status_scores.get(status, 5)
        score += s_score
        if status in ("Won", "Negotiation", "Qualified"):
            reasons.append(f"Status: {status}")

        last_contact = cust.get("last_contact", "")
        if last_contact:
            try:
                lc = datetime.strptime(last_contact, "%Y-%m-%d %H:%M:%S")
                days_ago = (datetime.now() - lc).days
                if days_ago <= 30:
                    score += 20
                    reasons.append("Contacted recently")
                elif days_ago <= 90:
                    score += 10
                    reasons.append("Moderate contact recency")
                else:
                    score -= 10
                    reasons.append("Not contacted recently")
            except Exception:
                pass

        score = max(0, min(100, round(score)))
        if score >= 75:
            priority = "High"
        elif score >= 45:
            priority = "Medium"
        else:
            priority = "Low"

        scored.append({
            "_id": str(cust["_id"]),
            "name": cust.get("name"),
            "company": cust.get("company"),
            "status": status,
            "deal_value": deal,
            "last_contact": last_contact,
            "score": score,
            "priority": priority,
            "reasons": reasons,
        })

    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored
