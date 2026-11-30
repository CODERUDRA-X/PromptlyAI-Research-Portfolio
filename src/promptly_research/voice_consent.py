"""Demonstration challenge gate for consent-sensitive voice workflows.

Important: transcript matching does not identify a speaker or prove consent/ownership.
This module does not clone, synthesize, or detect voices.
"""
from __future__ import annotations

import hashlib
import hmac
import secrets
import time
from dataclasses import dataclass

_WORDS = ("amber", "birch", "cobalt", "delta", "ember", "fern", "granite", "harbor",
          "indigo", "juniper", "kestrel", "lilac", "marble", "nectar", "orbit", "pine",
          "quartz", "river", "silver", "timber", "ultra", "velvet", "willow", "xenon", "yarrow", "zephyr")


@dataclass(frozen=True)
class ConsentChallenge:
    session_id: str
    nonce: str
    phrase: str
    expires_at: int
    signature: str


def _sign(secret: bytes, session_id: str, nonce: str, phrase: str, expires_at: int) -> str:
    payload = f"{session_id}|{nonce}|{phrase}|{expires_at}".encode("utf-8")
    return hmac.new(secret, payload, hashlib.sha256).hexdigest()


def issue_challenge(secret: bytes, session_id: str, ttl_seconds: int = 120, now: int | None = None) -> ConsentChallenge:
    if len(secret) < 32:
        raise ValueError("secret must be at least 32 bytes")
    if not session_id.strip():
        raise ValueError("session_id is required")
    if not 10 <= ttl_seconds <= 600:
        raise ValueError("ttl_seconds must be between 10 and 600")
    issued = int(time.time() if now is None else now)
    phrase = " ".join(secrets.choice(_WORDS) for _ in range(4))
    nonce = secrets.token_urlsafe(24)
    expiry = issued + ttl_seconds
    signature = _sign(secret, session_id, nonce, phrase, expiry)
    return ConsentChallenge(session_id, nonce, phrase, expiry, signature)


def verify_challenge(
    challenge: ConsentChallenge,
    transcript: str,
    secret: bytes,
    *,
    consent_attested: bool,
    consumed_nonces: set[str],
    now: int | None = None,
) -> tuple[bool, str]:
    """Verify challenge integrity, explicit UI attestation, phrase, expiry, and replay.

    `consumed_nonces` must be a durable, shared, atomic store in production. A Python set
    only protects a single process and is provided here for a local proof of concept.
    """
    current = int(time.time() if now is None else now)
    expected_signature = _sign(secret, challenge.session_id, challenge.nonce, challenge.phrase, challenge.expires_at)
    if not hmac.compare_digest(expected_signature, challenge.signature):
        return False, "invalid_signature"
    if current > challenge.expires_at:
        return False, "challenge_expired"
    if challenge.nonce in consumed_nonces:
        return False, "replay_detected"
    if not consent_attested:
        return False, "explicit_consent_required"
    normalized = " ".join((transcript or "").casefold().split())
    expected = " ".join(challenge.phrase.casefold().split())
    if not hmac.compare_digest(normalized, expected):
        return False, "challenge_phrase_mismatch"
    consumed_nonces.add(challenge.nonce)
    return True, "challenge_and_attestation_validated_not_identity_verified"
