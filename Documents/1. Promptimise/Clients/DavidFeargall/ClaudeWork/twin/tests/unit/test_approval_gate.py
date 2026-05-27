"""Tests for the approval gate — trust model enforcement."""

from twin.integrations.base import ApprovalGate, WritePayload


def test_submit_and_retrieve_pending():
    gate = ApprovalGate()
    payload = WritePayload(
        connector_name="airtable",
        operation="update_record",
        target="Positions",
        record_id="rec123",
        fields={"Status": "Closed"},
        old_values={"Status": "Active"},
        rationale="Position filled",
    )
    gate.submit(payload)

    pending = gate.get_pending()
    assert len(pending) == 1
    assert pending[0].connector_name == "airtable"
    assert not pending[0].approved


def test_approve_removes_from_pending():
    gate = ApprovalGate()
    payload = WritePayload(
        connector_name="airtable",
        operation="update_record",
        target="Waves",
        fields={"Review status": "Complete"},
    )
    gate.submit(payload)
    gate.approve(0)

    pending = gate.get_pending()
    assert len(pending) == 0


def test_approved_payload_has_timestamp():
    gate = ApprovalGate()
    payload = WritePayload(
        connector_name="airtable",
        operation="update_record",
        target="Deals",
        fields={"Stage": "Offer"},
    )
    gate.submit(payload)
    approved = gate.approve(0)

    assert approved.approved is True
    assert approved.approved_at is not None
