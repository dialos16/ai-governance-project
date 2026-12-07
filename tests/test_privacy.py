from app.privacy import mask_pii


def test_mask_email_and_phone():
    raw = "My name is John. Contact me at john@example.com or +123456789."
    masked, detected = mask_pii(raw)
    assert masked == "My name is John. Contact me at [EMAIL] or [PHONE]."
    assert "EMAIL" in detected
    assert "PHONE" in detected


def test_no_pii_unchanged():
    raw = "How do I download my monthly invoice?"
    masked, detected = mask_pii(raw)
    assert masked == raw
    assert detected == []