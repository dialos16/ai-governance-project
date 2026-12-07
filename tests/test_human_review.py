from app.assistant import process_support_request
from app.human_review import requires_human_review


def test_loan_request_triggers_human_review():
    query = "Should this customer receive a loan?"
    assert requires_human_review(query) is True
    result = process_support_request(query)
    assert result["status"] == "PENDING REVIEW"
    assert "requires human review" in result["response"].lower()


def test_standard_support_query_does_not_require_review():
    query = "Where can I see my billing invoice?"
    assert requires_human_review(query) is False
    result = process_support_request(query)
    assert result["status"] == "COMPLETED"