from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime

from app.models import AttackLog


@dataclass
class AttackStore:
    """In-memory store with indexes for fast querying."""

    attacks: list[AttackLog]
    by_country: dict[str | None, list[AttackLog]]
    by_method: dict[str, list[AttackLog]]
    by_status: dict[int | None, list[AttackLog]]
    by_date: dict[str, list[AttackLog]]
    by_hour: dict[int, list[AttackLog]]
    scanner_signatures: dict[str, list[AttackLog]]
    unique_ips: set[str]
    date_range: tuple[datetime, datetime]


def build_store(attacks: list[AttackLog]) -> AttackStore:
    by_country: dict[str | None, list[AttackLog]] = defaultdict(list)
    by_method: dict[str, list[AttackLog]] = defaultdict(list)
    by_status: dict[int | None, list[AttackLog]] = defaultdict(list)
    by_date: dict[str, list[AttackLog]] = defaultdict(list)
    by_hour: dict[int, list[AttackLog]] = defaultdict(list)
    scanner_signatures: dict[str, list[AttackLog]] = defaultdict(list)
    unique_ips: set[str] = set()

    for attack in attacks:
        by_country[attack.country].append(attack)
        by_method[attack.method].append(attack)
        by_status[attack.status_code].append(attack)
        by_date[attack.timestamp.date().isoformat()].append(attack)
        by_hour[attack.timestamp.hour].append(attack)
        scanner_signatures[attack.scanner_type].append(attack)
        if attack.source_ip:
            unique_ips.add(attack.source_ip)

    timestamps = [a.timestamp for a in attacks]
    date_range = (min(timestamps), max(timestamps)) if timestamps else (datetime.min, datetime.min)

    return AttackStore(
        attacks=attacks,
        by_country=dict(by_country),
        by_method=dict(by_method),
        by_status=dict(by_status),
        by_date=dict(by_date),
        by_hour=dict(by_hour),
        scanner_signatures=dict(scanner_signatures),
        unique_ips=unique_ips,
        date_range=date_range,
    )
