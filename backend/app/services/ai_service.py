import os
from fastapi import HTTPException
import json
from dotenv import load_dotenv
from app.database import get_collection
from app.models import AIResponse

load_dotenv()

LLM_API_KEY = os.getenv("LLM_API_KEY", "").strip()
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://api.openai.com/v1").strip().rstrip("/")
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini").strip()


def build_context(question: str) -> str:
    coll = get_collection()

    q = question.lower()
    context_parts = []

    context_parts.append(f"Total customers: {coll.count_documents({})}")

    status_counts = {}
    for doc in coll.aggregate([{"$group": {"_id": "$status", "count": {"$sum": 1}}}]):
        status_counts[doc["_id"]] = doc["count"]
    context_parts.append(f"Status breakdown: {json.dumps(status_counts)}")

    industry_counts = {}
    for doc in coll.aggregate([{"$group": {"_id": "$industry", "count": {"$sum": 1}}}]):
        industry_counts[doc["_id"]] = doc["count"]
    context_parts.append(f"Industry breakdown: {json.dumps(industry_counts)}")

    deal_stats = list(coll.aggregate([
        {"$group": {
            "_id": None,
            "total": {"$sum": "$deal_value"},
            "avg": {"$avg": "$deal_value"},
            "max": {"$max": "$deal_value"},
        }}
    ]))
    if deal_stats:
        context_parts.append(
            f"Deal stats - Total: {deal_stats[0]['total']:,.0f}, "
            f"Avg: {deal_stats[0]['avg']:,.0f}, Max: {deal_stats[0]['max']:,.0f}"
        )

    priority_keywords = ["highest", "top", "best", "valuable", "contact first", "prioritize", "reach out", "follow up", "recommend"]
    if any(k in q for k in priority_keywords):
        top = list(coll.find({}, {"name": 1, "company": 1, "deal_value": 1, "status": 1, "last_contact": 1, "_id": 0})
                   .sort("deal_value", -1).limit(10))
        context_parts.append(f"Top customers by deal value: {json.dumps(top, default=str)}")

    contact_keywords = ["contact", "reach", "follow", "touch", "recent", "last_contact", "prioritize"]
    if any(k in q for k in contact_keywords):
        from datetime import datetime, timedelta
        cutoff = datetime.now() - timedelta(days=30)
        recent = list(coll.find(
            {"last_contact": {"$gte": cutoff}},
            {"name": 1, "company": 1, "status": 1, "deal_value": 1, "last_contact": 1, "_id": 0}
        ).sort("last_contact", -1).limit(10))
        context_parts.append(f"Recently contacted customers: {json.dumps(recent, default=str)}")

        old = list(coll.find(
            {"last_contact": {"$lt": cutoff}},
            {"name": 1, "company": 1, "status": 1, "deal_value": 1, "last_contact": 1, "_id": 0}
        ).sort("last_contact", 1).limit(10))
        context_parts.append(f"Not contacted recently customers: {json.dumps(old, default=str)}")

    if any(k in q for k in ["risk", "lost", "inactive", "churn"]):
        at_risk = list(coll.find({"status": "Lost"}, {"name": 1, "company": 1, "status": 1, "deal_value": 1, "_id": 0}).limit(10))
        context_parts.append(f"Lost customers: {json.dumps(at_risk, default=str)}")

    return "\n".join(context_parts)


async def ask_ai(question: str) -> AIResponse:
    if not LLM_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="LLM_API_KEY not configured. Please set it in backend/.env",
        )

    context = build_context(question)

    system_prompt = (
        "You are an AI assistant for a customer intelligence system. "
        "Use ONLY the provided context to answer the user's question. "
        "Do NOT make up any customer names, companies, or numbers. "
        "If the context does not contain enough information, clearly state that. "
        "Respond with a JSON object having keys: answer (string), key_points (list of strings), "
        "recommendations (list of strings)."
    )

    user_prompt = f"Context:\n{context}\n\nQuestion: {question}\n\nRespond in the required JSON format."

    import httpx

    async with httpx.AsyncClient(timeout=60.0) as client:
        response = await client.post(
            f"{LLM_BASE_URL}/chat/completions",
            headers={
                "Authorization": f"Bearer {LLM_API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": LLM_MODEL,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                "temperature": 0.3,
            },
        )
        response.raise_for_status()
        data = response.json()
        if "error" in data:
            raise HTTPException(
                status_code=502,
                detail=f"LLM provider error: {data['error']}",
            )
        choices = data.get("choices")
        if not choices:
            raise HTTPException(
                status_code=502,
                detail=f"Unexpected LLM response format: {json.dumps(data)[:500]}",
            )
        content = choices[0]["message"]["content"]

    try:
        parsed = json.loads(content)
        return AIResponse(
            answer=parsed.get("answer", content),
            key_points=parsed.get("key_points", []),
            recommendations=parsed.get("recommendations", []),
        )
    except json.JSONDecodeError:
        return AIResponse(answer=content, key_points=[], recommendations=[])
