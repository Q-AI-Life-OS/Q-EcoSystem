from qintel_redact import (
    detect_credit_card,
    detect_email,
    detect_nhs_number,
    detect_phone,
    gdpr_report,
    redact_credit_cards,
    redact_text,
)


def test_redact_text():
    result = redact_text("Email jane@example.com or call 020 7946 0958.")

    assert result.text == "Email [EMAIL] or call [PHONE]."
    assert result.detected["email"] == 1
    assert result.detected["phone"] == 1
    assert result.redacted


def test_email_detection():
    assert detect_email("Contact support@example.co.uk")
    assert not detect_email("No address here")


def test_phone_detection():
    assert detect_phone("Call 020 7946 0958")
    assert not detect_phone("No phone number")


def test_credit_card_luhn():
    # Known valid test card number.
    number = "4111 1111 1111 1111"
    assert detect_credit_card(number)
    assert redact_credit_cards(number) == "[CARD]"
    assert not detect_credit_card("4111 1111 1111 1112")


def test_nhs_number_checksum():
    assert detect_nhs_number("943 476 5919")
    assert not detect_nhs_number("943 476 5918")


def test_gdpr_report():
    report = gdpr_report("jane@example.com")

    assert report["contains_personal_data"] is True
    assert "email" in report["detected_categories"]
