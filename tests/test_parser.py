from src.parser import build_search_expr, format_fda_date, normalize_510k, normalize_recall


def test_format_fda_date():
    assert format_fda_date("20261129") == "2026-11-29"
    assert format_fda_date("2026-11-29") == "2026-11-29"


def test_normalize_510k():
    row = normalize_510k({
        "k_number": "K263887",
        "device_name": "CORIOGRAPH Pre-Op Planning",
        "applicant": "Blue Belt Technologies, Inc.",
        "contact": "Miriam  Wilcox",
        "advisory_committee_description": "Orthopedic",
        "decision_description": "Substantially Equivalent",
        "decision_date": "2026-11-29",
        "clearance_type": "Traditional",
        "city": "Pittsburgh",
        "state": "PA",
        "country_code": "US",
        "openfda": {"device_class": "2"},
    })
    assert row["recordId"] == "K263887"
    assert row["contact"] == "Miriam Wilcox"
    assert row["deviceClass"] == "2"
    assert row["fdaUrl"] == "https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K263887"


def test_normalize_recall_and_search():
    row = normalize_recall("device_recalls", {
        "recall_number": "Z-0515-2027",
        "event_id": "100170",
        "product_description": "SafeGuide Guidewires",
        "recalling_firm": "Diversatek Healthcare",
        "classification": "Class I",
        "status": "Ongoing",
        "report_date": "20261209",
        "reason_for_recall": "Sterility compromise",
        "state": "WI",
    })
    assert row["date"] == "2026-12-09"
    assert row["category"] == "Class I"
    assert row["fdaUrl"] == "https://www.accessdata.fda.gov/scripts/ires/?Event=100170"
    expr = build_search_expr("device_recalls", query="guidewire", classification="Class I", state="wi")
    assert 'classification:"Class I"' in expr and 'state:"WI"' in expr
