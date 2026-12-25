#!/usr/bin/env python3
"""藥物頁的「在地仿單（SmPC）」區塊 —— EuTxGNN 薄殼（2026-12-25 建）。

共用程式在母 repo `.claude/local_smpc_lib.py`，adapter 在 `.claude/local_smpc_ema.py`，
兩份都由 .claude/sync_site_tools.py 同步到 `tools/txgnn/.claude/`；本檔只給一份設定，
不重複實作抓取、切段、節錄、gate。做法與理由同 NlTxGNN 試點（2026-12-25）。

語言＝英文（`docs/_config.yml` 的 `lang: "en"`，頁面與標題全是英文；本站是歐盟站、不屬單一國家，
EMA 的官方工作語言是英文，所以取 EMA 的英文 EPAR product information）。

為什麼取 4.1（Therapeutic indications）：頁面上原本沒有任何地方寫 EMA 核准的適應症原文
（EU 市場段落的程式表只有產品名、成分與狀態）；5.1 講的是藥效學／作用機轉，跟頁面既有的
作用機轉區塊（取自美國 FDA 仿單）重複。EMA 的 4.1 跟 FDA 仿單是兩份不同主管機關的不同文字。

鍵：`snapshots/eu_licenses.json.gz` 的 own（EMA product number，本站存小寫「emea/h/c/000252」，
  讀進來就統一成大寫，跟同頁程式許可證表一致）→ EMA medicines report 完全比對。對不到就列待查，不做名稱比對。

用法：見 FITxGNN／NlTxGNN 同名檔（--cache／--list／--check／--verify）。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "txgnn" / ".claude"))
import local_smpc_lib as L  # noqa: E402
import local_smpc_ema as EMA  # noqa: E402,F401

# 本站快照的 own 把 EMA 產品編號存成小寫（emea/h/c/000252），但同一頁的程式許可證表印的是
# 大寫（EMEA/H/C/000252）。這裡在讀快照時統一成大寫，區塊、紀錄與 gate 都用同一份，
# 頁面上兩處寫法一致；adapter 本來就不分大小寫比對，命中結果不變。
_snapshot_own_raw = L.snapshot_own


def _snapshot_own_upper(cfg):
    return {k: {i.upper() for i in v} for k, v in _snapshot_own_raw(cfg).items()}


L.snapshot_own = _snapshot_own_upper

DOCS = ROOT / "docs"

CFG = {
    "site": "EuTxGNN",
    "label": "在地仿單（SmPC）區塊",
    "adapter": "ema",
    "lang": "en",
    "prefix": "eu-lsmpc",
    "key_name": "EMA product number",
    "heading": "## Authorised indications (EMA product information)",
    "before": [r"^## Cytotoxicity\b", r"^## Safety Considerations\b", r"^## Conclusion and Next Steps\b",
               r"^<!-- review:begin log -->", r"^## Review Log\b", r"^## Disclaimer\b"],
    "section": "4.1 Therapeutic indications",
    "head_re": re.compile(r"^[ \t\x0c]*4[.,]?1[.)]?[ \t]*\n?\s*Therapeutic indications?[ \t]*:?[ \t]*$", re.M),
    "next_re": re.compile(r"^[ \t\x0c]*4[.,]?2[.)]?(?:[ \t]|\n)", re.M),
    "excerpt_opts": {"min_len": 60, "max_sent": 4, "max_len": 700, "hard_max": 1100,
                     "max_lines": 8, "min_total": 8},
    "junk_re": re.compile(r"^(?:Page\s*\d|EMA/|EMEA/)", re.I),
    "indication_words": re.compile(
        r"indicated|indication|treatment|treating|prevention|prophylaxis|relief|used (?:for|in|as)|"
        r"diagnos|vaccin|substitution|an(?:a)?esthe|therapy|adults|patients|children", re.I),
    # 原條件不動，另加一組：4.1 有時只是一串病名，沒有任何適應症動詞
    "not_indication": re.compile(r"^\s*(?:Posology|Contraindications|Hypersensitivity|Special warnings|"
                                 r"The recommended dose|Method of administration)", re.I),
    "snapshot": ROOT / "snapshots" / "eu_licenses.json.gz",
    "snapshot_key": "own",
    "drugs_dir": DOCS / "_drugs",
    "reviews_file": DOCS / "_data" / "drug_reviews.json",
    "uncertain_file": DOCS / "_data" / "drug_reviews_uncertain.json",
    "sections_file": ROOT / "config" / "local_smpc_sections.json",
    "uncertain_source": "local smpc",
    "uncertain_issue": "No EMA product information section 4.1 could be found for this page",
    "doc_lang_re": re.compile(r"SUMMARY OF PRODUCT CHARACTERISTICS|Therapeutic indications|"
                              r"Posology and method of administration"),
    # 找不到來源時寫進待查清單的原因（共用程式的預設值是試點站的荷蘭文，這裡改成本站語言）
    "why_wrong_lang": "document is not in English (EMA served another language version)",
    "why_no_section": "no section {section}",
    "why_unusable": "(section {section} has no usable text)",
    "why_no_key": "no {key} for this medicine in {snap}",
    "max_candidates": 4,
    "via": "EMA, medicines report (xlsx) + EPAR product information (PDF)",
    "lead": ("The text below is quoted verbatim from section {section} of the product information "
             "(summary of product characteristics) for {product} (EMA product number {licence_id}), "
             "as published by the {regulator}. It is the authorised indication of the medicine itself — "
             "not a prediction made on this page. Other products containing the same active substance may "
             "have a different authorised indication."),
    "tail": ("Source: [{title}]({url}), section {section}; EMA product number {licence_id}; "
             "product information updated {doc_date}; accessed {accessed}."),
    "source_title": "{product} — product information ({regulator})",
    "summary": "Section {section} of the EMA product information for {product} added as a quotation",
    "finding": ("頁面原本沒有 EMA 核准適應症的原文（EU 市場段落的程式表只有產品名、成分與狀態）。"
                "核准適應症是藥品本身的事實、不是模型預測，依 EMA 的英文 EPAR product information 4.1 原文節錄補上一個區塊，"
                "附可點的出處、EMA 產品編號、更新日與取用日期。模型預測、證據等級與其他正文不動。"),
    "note": ("The authorised indication was not in the data compiled for this report; this section quotes "
             "section {section} of the EMA product information ({regulator})."),
    "method": "scripts/build_local_smpc_reviews.py（2026-12-25 建；共用程式 tools/txgnn/.claude/local_smpc_lib.py、local_smpc_ema.py）",
    "reason_no_candidate": ("none of the {n} EMA product numbers for this medicine is an authorised "
                            "single-active-substance product (combination products are not used)"),
    "reason_no_section": "the EMA product information documents found contain no usable section {section}",
}


def gate_errors():
    """gate（scripts/check_seo_docs.py）用：共用四項＋本 adapter 的語言檢查（第五項）。"""
    return L.gate_errors(CFG) + EMA.lang_gate_errors(CFG)


if __name__ == "__main__":
    # --check 走本檔的 gate_errors（共用四項＋語言那一項）；共用程式的 main 只跑共用四項，
    # 兩邊要一樣，不然命令列看起來過了、check_seo_docs.py 卻擋。
    if "--check" in sys.argv[1:]:
        _errs = gate_errors()
        for _e in _errs:
            print("  -", _e)
        print(f"{CFG['label']}守門：{'✗ ' + str(len(_errs)) + ' 項' if _errs else '✓'}")
        sys.exit(1 if _errs else 0)
    sys.exit(L.main(CFG))
