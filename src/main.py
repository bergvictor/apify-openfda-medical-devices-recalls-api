"""Apify Actor entry point for FDA 510(k) Medical Devices & Drug/Device Recalls API."""
from __future__ import annotations

import asyncio
from typing import Any
from urllib.parse import quote

import httpx
from apify import Actor

from .parser import build_search_expr, normalize_510k, normalize_recall

ENDPOINTS = {
    "510k": ("https://api.fda.gov/device/510k.json", "decision_date:desc"),
    "device_recalls": ("https://api.fda.gov/device/enforcement.json", "report_date:desc"),
    "drug_recalls": ("https://api.fda.gov/drug/enforcement.json", "report_date:desc"),
    "food_recalls": ("https://api.fda.gov/food/enforcement.json", "report_date:desc"),
}
HEADERS = {
    "User-Agent": "VimplementOpenFDAAPI/1.0 (+https://apify.com/vimplement)",
    "Accept": "application/json",
}
SEEN_KEY = "SEEN_FDA_RECORD_IDS"


async def _fetch_dataset(
    client: httpx.AsyncClient,
    *,
    dataset: str,
    query: str,
    classification: str,
    status: str,
    state: str,
    max_items: int,
    only_new: bool,
    seen_ids: set[str],
) -> list[dict[str, Any]]:
    if dataset not in ENDPOINTS:
        return []
    base_url, sort_expr = ENDPOINTS[dataset]
    search_expr = build_search_expr(
        dataset,
        query=query,
        classification=classification,
        status=status,
        state=state,
    )

    rows: list[dict[str, Any]] = []
    local_seen: set[str] = set()
    page_size = min(100, max(25, max_items))
    max_pages = min(6, (max_items // page_size) + 2)

    for page in range(max_pages):
        if len(rows) >= max_items:
            break
        skip = page * page_size
        url = f"{base_url}?sort={sort_expr}&limit={page_size}&skip={skip}"
        if search_expr:
            # openFDA expects literal '+' as Lucene separator inside search=...
            encoded = quote(search_expr, safe='+:"()')
            url += f"&search={encoded}"
        try:
            r = await client.get(url, timeout=18.0)
            if r.status_code == 404:
                break
            r.raise_for_status()
            payload = r.json()
        except Exception as exc:
            Actor.log.warning(f"OpenFDA error ({dataset}, page={page}): {exc}")
            break

        batch = payload.get("results") or []
        if not batch:
            break
        for raw in batch:
            row = normalize_510k(raw) if dataset == "510k" else normalize_recall(dataset, raw)
            rid = f"{dataset}:{row.get('recordId') or ''}"
            if not row.get("recordId") or rid in local_seen or (only_new and rid in seen_ids):
                continue
            local_seen.add(rid)
            rows.append(row)
            if len(rows) >= max_items:
                break
        if len(batch) < page_size:
            break

    return rows


async def main() -> None:
    async with Actor:
        inp = await Actor.get_input() or {}
        datasets = [str(d).strip().lower() for d in (inp.get("datasets") or ["510k", "device_recalls"]) if str(d).strip().lower() in ENDPOINTS]
        if not datasets:
            datasets = ["510k", "device_recalls"]
        query = str(inp.get("query") or "").strip()
        classification = str(inp.get("classification") or "").strip()
        status = str(inp.get("status") or "").strip()
        state = str(inp.get("state") or "").strip()
        only_new = bool(inp.get("onlyNew", False))
        state_store_name = str(inp.get("stateStoreName") or "openfda-seen").strip() or "openfda-seen"
        max_per = max(1, min(500, int(inp.get("maxResultsPerDataset", 25))))

        seen_store = None
        seen_ids: set[str] = set()
        if only_new:
            seen_store = await Actor.open_key_value_store(name=state_store_name)
            prev = await seen_store.get_value(SEEN_KEY)
            if isinstance(prev, list):
                seen_ids = {str(x) for x in prev}

        async with httpx.AsyncClient(headers=HEADERS, timeout=20.0) as client:
            batches = await asyncio.gather(
                *[
                    _fetch_dataset(
                        client,
                        dataset=ds,
                        query=query,
                        classification=classification,
                        status=status,
                        state=state,
                        max_items=max_per,
                        only_new=only_new,
                        seen_ids=seen_ids,
                    )
                    for ds in datasets
                ]
            )

        final_rows: list[dict[str, Any]] = []
        counts: dict[str, int] = {}
        for ds, batch in zip(datasets, batches):
            counts[ds] = len(batch)
            final_rows.extend(batch)

        final_rows.sort(key=lambda r: str(r.get("date") or ""), reverse=True)
        if final_rows:
            await Actor.push_data(final_rows)
            try:
                await Actor.charge(event_name="record-extracted", count=len(final_rows))
            except Exception:
                pass
            if only_new and seen_store is not None:
                seen_ids.update(f"{r['dataset']}:{r['recordId']}" for r in final_rows if r.get("recordId"))
                await seen_store.set_value(SEEN_KEY, sorted(seen_ids)[-5000:])

        await Actor.set_value(
            "OUTPUT",
            {
                "ok": len(final_rows),
                "total": len(final_rows),
                "byDataset": counts,
                "query": query or None,
                "onlyNew": only_new,
            },
        )
