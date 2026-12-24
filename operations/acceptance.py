"""Compare an offer acceptance with the exact catalog bytes. Pure; grants nothing."""

from __future__ import annotations

import hashlib
import json
import re
from typing import Any

KEYS = {"schema", "offer_id", "version", "digest"}
SCHEMA = "wellmanifest.offer/acceptance/v1"
DIGEST = re.compile(r"sha256:[0-9a-f]{64}")


def revision(catalog: bytes) -> dict[str, Any]:
    """Return the (offer_id, version, digest) tuple of one catalog file."""
    document = json.loads(catalog)
    if not isinstance(document, dict):
        raise ValueError("a catalog must be a JSON object")
    offer_id, version = document.get("id"), document.get("version")
    if not isinstance(offer_id, str) or not offer_id or type(version) is not int or version < 0:
        raise ValueError("a catalog must declare id and an integer version")
    return {
        "offer_id": offer_id,
        "version": version,
        "digest": "sha256:" + hashlib.sha256(catalog).hexdigest(),
    }


def acceptance_status(catalog: bytes, acceptance: Any) -> str:
    """Return NOT_ACCEPTED, CURRENT or REACCEPTANCE_REQUIRED."""
    current = revision(catalog)
    if acceptance is None:
        return "NOT_ACCEPTED"
    if (
        not isinstance(acceptance, dict)
        or set(acceptance) != KEYS
        or acceptance["schema"] != SCHEMA
        or not isinstance(acceptance["offer_id"], str)
        or type(acceptance["version"]) is not int
        or not isinstance(acceptance["digest"], str)
        or not DIGEST.fullmatch(acceptance["digest"])
    ):
        raise ValueError("invalid acceptance record")
    accepted = {key: acceptance[key] for key in current}
    return "CURRENT" if accepted == current else "REACCEPTANCE_REQUIRED"
