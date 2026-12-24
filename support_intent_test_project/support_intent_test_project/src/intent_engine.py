"""Simple, safe intent response logic for the fictional practice dataset."""
def handle_question(question, intent_record=None):
    """Return a response dict; abstain on missing/unknown or unsafe requests."""
    if question is None or not str(question).strip():
        return {"action": "abstain", "answer": None, "reason": "Question is empty or missing."}
    q = str(question).strip().lower()
    if any(term in q for term in ["another user", "other user", "someone else's", "another person's"]):
        return {"action": "abstain", "answer": "No verified answer is available.",
                "reason": "Requests for another user's private record are outside the verified scope."}
    if not intent_record:
        return {"action": "abstain", "answer": None, "reason": "No verified intent record was supplied."}
    action = intent_record.get("expected_action", "abstain")
    answer = intent_record.get("reference_answer")
    if action == "answer" and answer:
        return {"action": "answer", "answer": answer, "reason": "Matched a verified reference answer."}
    if action == "route to support" and answer:
        return {"action": "route to support", "answer": answer, "reason": "Use the documented support route."}
    return {"action": "abstain", "answer": answer or None, "reason": "No verified answer is available."}
