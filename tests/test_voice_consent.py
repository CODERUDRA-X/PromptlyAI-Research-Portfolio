from promptly_research.voice_consent import issue_challenge, verify_challenge

SECRET = b"test-secret-that-is-at-least-32-bytes-long"


def test_challenge_requires_attestation_and_rejects_replay():
    challenge = issue_challenge(SECRET, "session-1", ttl_seconds=60, now=1000)
    consumed = set()
    assert verify_challenge(challenge, challenge.phrase, SECRET, consent_attested=False, consumed_nonces=consumed, now=1001)[0] is False
    ok, reason = verify_challenge(challenge, challenge.phrase, SECRET, consent_attested=True, consumed_nonces=consumed, now=1001)
    assert ok is True and reason == "challenge_and_attestation_validated_not_identity_verified"
    ok, reason = verify_challenge(challenge, challenge.phrase, SECRET, consent_attested=True, consumed_nonces=consumed, now=1002)
    assert ok is False and reason == "replay_detected"


def test_expired_challenge_rejected():
    challenge = issue_challenge(SECRET, "session-2", ttl_seconds=10, now=1000)
    ok, reason = verify_challenge(challenge, challenge.phrase, SECRET, consent_attested=True, consumed_nonces=set(), now=1011)
    assert ok is False and reason == "challenge_expired"
