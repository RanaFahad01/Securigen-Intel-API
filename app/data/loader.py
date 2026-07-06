import json
from datetime import datetime

from app.data.scanner_patterns import classify_scanner
from app.data.store import AttackStore, build_store
from app.models import AttackLog


def load_attack_store(path: str) -> AttackStore:
    with open(path, encoding="utf-8") as f:
        raw_attacks = json.load(f)

    attacks = []
    for raw in raw_attacks:
        user_agent = raw.get("user_agent")
        attacks.append(
            AttackLog(
                id=raw["id"],
                timestamp=datetime.fromisoformat(raw["timestamp"]),
                source_ip=raw.get("source_ip"),
                country=raw.get("country"),
                method=raw["method"],
                path=raw["path"],
                query_string=raw.get("query_string"),
                headers=raw.get("headers") or {},
                user_agent=user_agent,
                body=raw.get("body"),
                status_code=raw.get("status_code"),
                honeypot_id=raw["honeypot_id"],
                cve_ids=raw.get("cve_ids") or [],
                scanner_type=classify_scanner(user_agent),
            )
        )

    return build_store(attacks)
