"""Pure OpenFDA 510(k) and Enforcement Recall normalization and search helpers."""
from __future__ import annotations

import re
from typing import Any

_WS_RE = re.compile(r"\s+")


def _clean(val: Any, max_len: int | None = None) -> str | None:
    if val is None:
        return None
    s = _WS_RE.sub(" ", str(val)).strip()
    if not s:
        return None
    return s[:max_len] if max_len else s


def format_fda_date(raw: Any) -> str | None:
    s = _clean(raw)
    if not s:
        return None
    if len(s) == 8 and s.isdigit():
        return f"{s[:4]}-{s[4:6]}-{s[6:8]}"
    return s


def build_search_expr(
    dataset: str,
    *,
    query: str = "",
    classification: str = "",
    status: str = "",
    state: str = "",
) -> str | None:
    parts: list[str] = []
    q = _clean(query)
    if q:
        safe = q.replace('"', "").strip()
        if dataset == "510k":
            parts.append(f'(device_name:"{safe}"+applicant:"{safe}"+advisory_committee_description:"{safe}")')
        else:
            parts.append(f'(product_description:"{safe}"+recalling_firm:"{safe}"+reason_for_recall:"{safe}")')

    st = _clean(state)
    if st:
        parts.append(f'state:"{st.upper()}"')

    if dataset != "510k":
        cls = _clean(classification)
        if cls:
            parts.append(f'classification:"{cls}"')
        rstat = _clean(status)
        if rstat:
            parts.append(f'status:"{rstat}"')

    return "+AND+".join(parts) if parts else None


def normalize_510k(raw: dict[str, Any]) -> dict[str, Any]:
    k_num = _clean(raw.get("k_number")) or ""
    openfda = raw.get("openfda") or {}
    return {
        "dataset": "510k",
        "recordId": k_num,
        "title": _clean(raw.get("device_name"), 400) or "",
        "firm": _clean(raw.get("applicant")),
        "contact": _clean(raw.get("contact")),
        "category": _clean(raw.get("advisory_committee_description")) or _clean(raw.get("advisory_committee")),
        "productCode": _clean(raw.get("product_code")),
        "deviceClass": _clean(openfda.get("device_class")),
        "status": _clean(raw.get("decision_description")) or _clean(raw.get("decision_code")),
        "date": format_fda_date(raw.get("decision_date")),
        "dateReceived": format_fda_date(raw.get("date_received")),
        "detail": _clean(raw.get("clearance_type")),
        "quantity": None,
        "distribution": None,
        "city": _clean(raw.get("city")),
        "state": _clean(raw.get("state")),
        "country": _clean(raw.get("country_code")),
        "fdaUrl": f"https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID={k_num}" if k_num else None,
    }


def normalize_recall(dataset: str, raw: dict[str, Any]) -> dict[str, Any]:
    rec_num = _clean(raw.get("recall_number")) or _clean(raw.get("event_id")) or ""
    event_id = _clean(raw.get("event_id"))
    return {
        "dataset": dataset,
        "recordId": rec_num,
        "title": _clean(raw.get("product_description"), 400) or "",
        "firm": _clean(raw.get("recalling_firm")),
        "contact": None,
        "category": _clean(raw.get("classification")),
        "productCode": _clean(raw.get("product_type")),
        "deviceClass": None,
        "status": _clean(raw.get("status")),
        "date": format_fda_date(raw.get("report_date")),
        "dateReceived": format_fda_date(raw.get("recall_initiation_date")),
        "detail": _clean(raw.get("reason_for_recall"), 800),
        "quantity": _clean(raw.get("product_quantity"), 200),
        "distribution": _clean(raw.get("distribution_pattern"), 300),
        "city": _clean(raw.get("city")),
        "state": _clean(raw.get("state")),
        "country": _clean(raw.get("country")),
        "fdaUrl": f"https://www.accessdata.fda.gov/scripts/ires/?Event={event_id}" if event_id else None,
    }
