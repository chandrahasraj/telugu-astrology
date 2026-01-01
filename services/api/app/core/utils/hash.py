from __future__ import annotations

import hashlib


def hash_name(first: str, last: str) -> str:
    combined = f"{first.strip().lower()}:{last.strip().lower()}".encode("utf-8")
    return hashlib.sha256(combined).hexdigest()
