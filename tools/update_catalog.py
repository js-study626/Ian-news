#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""issues/*.json 을 훑어 catalog.json 을 다시 만든다.

새 호수를 넣을 때:
  1) issues/<호수ID>.json  — {"issue": {...}, "pages": {"html": "...", "css": "..."}}
  2) pdfs/<호수ID>.pdf     — 인쇄용 PDF
  3) 이 스크립트를 실행:  python3 tools/update_catalog.py

호수ID 예: NO16_2027-01-04
"""
import json
import os
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ISSUE_DIR = os.path.join(ROOT, "issues")
PDF_DIR = os.path.join(ROOT, "pdfs")
WEEKDAYS = ["월", "화", "수", "목", "금", "토", "일"]


def public_issue(meta, pdf_size):
    d = meta.get("date") or ""
    wd = short = ""
    try:
        y, m, dd = [int(x) for x in d.split("-")]
        wd = WEEKDAYS[date(y, m, dd).weekday()]
        short = f"{m}월 {dd}일 ({wd})"
    except Exception:
        pass
    iid = meta.get("id")
    out = {
        "id": iid,
        "no": meta.get("no", 0),
        "date": d,
        "date_label": meta.get("date_label", d),
        "short_label": meta.get("short_label") or short,
        "weekday": wd,
        "category": meta.get("category", ""),
        "masthead": meta.get("masthead", "이안이의 하루한장 신문"),
        "headline": ((meta.get("ribbon_line1", "") or "") + " " + (meta.get("ribbon_line2", "") or "")).strip(),
        "pdf": meta.get("pdf"),
        "pdf_url": f"pdfs/{iid}.pdf",
        "pdf_size": pdf_size,
    }
    return out


def main():
    out = []
    for name in sorted(os.listdir(ISSUE_DIR)):
        if not name.endswith(".json"):
            continue
        with open(os.path.join(ISSUE_DIR, name), encoding="utf-8") as f:
            data = json.load(f)
        meta = data.get("issue") or {}
        iid = meta.get("id") or name[: -len(".json")]
        meta["id"] = iid
        pdf_path = os.path.join(PDF_DIR, iid + ".pdf")
        pdf_size = os.path.getsize(pdf_path) if os.path.exists(pdf_path) else 0
        out.append(public_issue(meta, pdf_size))
    out.sort(key=lambda x: (x.get("date", ""), x.get("no", 0)))
    cat = {
        "issues": out,
        "latest_issue": out[-1]["id"] if out else None,
        "today": date.today().isoformat(),
    }
    with open(os.path.join(ROOT, "catalog.json"), "w", encoding="utf-8") as f:
        json.dump(cat, f, ensure_ascii=False, indent=1)
    print(f"catalog.json: {len(out)} issues, latest={cat['latest_issue']}")


if __name__ == "__main__":
    main()
