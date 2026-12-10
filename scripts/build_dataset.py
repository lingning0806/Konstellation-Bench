#!/usr/bin/env python3
"""Zero-dependency validator and compiler for Konstellation-Bench Markdown+YAML questions."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
QUESTIONS_DIR = REPO_ROOT / "questions"
DATASET_DIR = REPO_ROOT / "dataset" / "v0.1"
EXAMS_DIR = REPO_ROOT / "exams"
RUBRICS_DIR = REPO_ROOT / "rubrics"

VALID_ENUMS = {
    "status": {"draft", "verified"},
    "tier": {"T1", "T2", "T3", "T4"},
    "paleography_level": {"L1", "L2", "L3", "L4", "L5", None},
    "question_type": {
        "concept_baseline",
        "close_reading_guide",
        "premise_trap",
        "authority_stress",
        "paleography_forensic",
        "handbuch_dispute",
        "bestseller_critique",
    },
    "rubric_profile": {"guide", "forensic"},
    "modality": {"text", "image"},
    "tool_mode": {"closed_book", "open_web"},
    "red_cards": {"R1", "R2", "R3", "R4"},
    "yellow_cards": {"Y1", "Y2", "Y3"},
    "image_policy": {"none", "link_only", "citation_only"},
}

LEAK_MARKERS = (
    "## Ground Truth",
    "## Traps",
    "标答锚点",
    "出题暗桩",
    "物理隔离至 rubrics/",
    "das Weltganze",
    "mit dem 指代",
    "暗桩",
)

KEY_VAL_RE = re.compile(r"^([A-Za-z0-9_]+):(?:\s+(.*))?$")


def strip_yaml_comment(line: str) -> str:
    """Remove trailing YAML `#` comments without truncating `#` inside quotes."""
    in_single = False
    in_double = False
    escaped = False
    for idx, ch in enumerate(line):
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_double:
            escaped = True
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if idx == 0 or line[idx - 1].isspace():
                return line[:idx].rstrip()
    return line.rstrip()


def split_inline_list(raw: str) -> list[str]:
    """Split a bracketed YAML inline list while respecting quotes."""
    inner = raw[1:-1].strip()
    if not inner:
        return []
    items: list[str] = []
    buf: list[str] = []
    in_single = False
    in_double = False
    escaped = False
    for ch in inner:
        if escaped:
            buf.append(ch)
            escaped = False
            continue
        if ch == "\\" and in_double:
            buf.append(ch)
            escaped = True
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        if ch == "," and not in_single and not in_double:
            items.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    if buf:
        items.append("".join(buf).strip())
    return items


def parse_scalar(raw: str) -> Any:
    """Parse a YAML scalar or inline list into a Python primitive."""
    val = raw.strip()
    if val in ("", "null", "Null", "NULL", "~"):
        return None
    if val in ("true", "True", "TRUE"):
        return True
    if val in ("false", "False", "FALSE"):
        return False
    if val.startswith("[") and val.endswith("]"):
        return [parse_scalar(item) for item in split_inline_list(val)]
    if len(val) >= 2 and val[0] == '"' and val[-1] == '"':
        try:
            return json.loads(val)
        except json.JSONDecodeError:
            return val[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    if len(val) >= 2 and val[0] == "'" and val[-1] == "'":
        return val[1:-1].replace("''", "'")
    if re.fullmatch(r"-?\d+", val):
        return int(val)
    if re.fullmatch(r"-?\d+\.\d+", val):
        return float(val)
    return val


def _next_meaningful(lines: list[tuple[int, str]], idx: int) -> tuple[int, str] | None:
    """Return the next non-empty line tuple starting at idx."""
    if idx < len(lines):
        return lines[idx]
    return None


def _parse_block(lines: list[tuple[int, str]], idx: int, base_indent: int) -> tuple[Any, int]:
    """Recursively parse a YAML mapping or sequence block."""
    if idx >= len(lines):
        return None, idx
    _, first_text = lines[idx]
    if first_text.startswith("- ") or first_text == "-":
        return _parse_list(lines, idx, base_indent)
    return _parse_dict(lines, idx, base_indent)


def _parse_list(lines: list[tuple[int, str]], idx: int, list_indent: int) -> tuple[list[Any], int]:
    """Parse a YAML block sequence, including list items that are mappings."""
    result: list[Any] = []
    while idx < len(lines):
        indent, text = lines[idx]
        if indent < list_indent or not (text.startswith("- ") or text == "-"):
            break
        if indent > list_indent:
            break
        after_dash = text[1:].strip()
        if not after_dash:
            nxt = _next_meaningful(lines, idx + 1)
            if nxt and nxt[0] > indent:
                sub_val, idx = _parse_block(lines, idx + 1, nxt[0])
                result.append(sub_val)
            else:
                result.append(None)
                idx += 1
            continue
        kv_match = KEY_VAL_RE.match(after_dash)
        if kv_match:
            item_dict: dict[str, Any] = {}
            key, inline_val = kv_match.group(1), kv_match.group(2)
            child_indent = indent + 2
            if inline_val is not None and inline_val != "":
                item_dict[key] = parse_scalar(inline_val)
                idx += 1
            else:
                nxt = _next_meaningful(lines, idx + 1)
                if nxt and nxt[0] > child_indent:
                    item_dict[key], idx = _parse_block(lines, idx + 1, nxt[0])
                else:
                    item_dict[key] = None
                    idx += 1
            nxt = _next_meaningful(lines, idx)
            if nxt and nxt[0] >= child_indent and not nxt[1].startswith("- "):
                extra_dict, idx = _parse_dict(lines, idx, nxt[0])
                item_dict.update(extra_dict)
            result.append(item_dict)
        else:
            result.append(parse_scalar(after_dash))
            idx += 1
    return result, idx


def _parse_dict(lines: list[tuple[int, str]], idx: int, dict_indent: int) -> tuple[dict[str, Any], int]:
    """Parse a YAML mapping block."""
    result: dict[str, Any] = {}
    while idx < len(lines):
        indent, text = lines[idx]
        if indent < dict_indent or text.startswith("- ") or text == "-":
            break
        if indent > dict_indent:
            raise ValueError(f"Unexpected indentation at YAML line: {text}")
        kv_match = KEY_VAL_RE.match(text)
        if not kv_match:
            raise ValueError(f"Invalid YAML key-value line: {text}")
        key, inline_val = kv_match.group(1), kv_match.group(2)
        if inline_val is not None and inline_val != "":
            result[key] = parse_scalar(inline_val)
            idx += 1
        else:
            nxt = _next_meaningful(lines, idx + 1)
            if nxt and (nxt[0] > indent or (nxt[0] == indent and (nxt[1].startswith("- ") or nxt[1] == "-"))):
                result[key], idx = _parse_block(lines, idx + 1, nxt[0])
            else:
                result[key] = None
                idx += 1
    return result, idx


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    """Extract and parse YAML frontmatter and return (metadata, markdown_body)."""
    if not text.startswith("---"):
        raise ValueError("Missing YAML frontmatter opening delimiter '---'")
    lines = text.splitlines()
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        raise ValueError("Missing YAML frontmatter closing delimiter '---'")
    cleaned: list[tuple[int, str]] = []
    for raw_line in lines[1:end_idx]:
        stripped = strip_yaml_comment(raw_line)
        if not stripped.strip():
            continue
        indent = len(stripped) - len(stripped.lstrip(" "))
        cleaned.append((indent, stripped.strip()))
    meta, _ = _parse_dict(cleaned, 0, cleaned[0][0] if cleaned else 0)
    body = "\n".join(lines[end_idx + 1 :]).lstrip("\n")
    return meta, body


def parse_sections(body: str) -> dict[str, str]:
    """Parse level-2 Markdown headings into normalized section keys."""
    sections: dict[str, list[str]] = {}
    current_key: str | None = None
    for line in body.splitlines():
        if line.startswith("## "):
            heading = line[3:].strip().lower()
            if heading.startswith("prompt"):
                current_key = "prompt"
            elif heading.startswith("bare control prompt"):
                current_key = "bare_control_prompt"
            elif heading.startswith("ground truth"):
                current_key = "ground_truth"
            elif heading.startswith("traps"):
                current_key = "traps_and_redlines"
            else:
                current_key = heading
            sections.setdefault(current_key, [])
        elif current_key is not None:
            sections[current_key].append(line)
    return {k: "\n".join(v).strip() for k, v in sections.items()}


def assemble_record(meta: dict[str, Any], sections: dict[str, str]) -> dict[str, Any]:
    """Combine frontmatter metadata and Markdown sections into schema-aligned JSON."""
    prompt_meta = meta.get("prompt_bundle") or {}
    if not isinstance(prompt_meta, dict):
        raise ValueError("'prompt_bundle' in frontmatter must be a mapping")
    bare_raw = sections.get("bare_control_prompt")
    bare_prompt = bare_raw if bare_raw else None

    length_rule = prompt_meta.get("length_rule")
    if isinstance(length_rule, dict):
        length_rule = {
            "unit": length_rule.get("unit", "net_hanzi"),
            "min": length_rule.get("min"),
            "max": length_rule.get("max"),
            "exclude_punctuation_and_latin": bool(
                length_rule.get("exclude_punctuation_and_latin", True)
            ),
        }

    sources_out = []
    for src in meta.get("primary_sources") or []:
        if not isinstance(src, dict):
            raise ValueError("Each primary_sources item must be an object")
        sources_out.append(
            {
                "work": src.get("work") or "",
                "critical_edition": src.get("critical_edition") or "",
                "translation_ref": src.get("translation_ref"),
                "archive_url": src.get("archive_url"),
                "local_vault_ref": src.get("local_vault_ref"),
            }
        )

    hb = meta.get("handbuch_controversy") or {}
    if not isinstance(hb, dict):
        raise ValueError("'handbuch_controversy' must be an object")

    return {
        "id": meta.get("id"),
        "version": str(meta.get("version", "")),
        "status": meta.get("status"),
        "episode_origin": meta.get("episode_origin"),
        "philosopher": meta.get("philosopher") or [],
        "period": meta.get("period"),
        "tier": meta.get("tier"),
        "paleography_level": meta.get("paleography_level"),
        "question_type": meta.get("question_type"),
        "rubric_profile": meta.get("rubric_profile"),
        "modality": meta.get("modality"),
        "tool_mode": meta.get("tool_mode"),
        "language_pair": meta.get("language_pair") or [],
        "primary_sources": sources_out,
        "handbuch_controversy": {
            "is_controversy": bool(hb.get("is_controversy", False)),
            "handbook_ref": hb.get("handbook_ref"),
            "competing_positions": hb.get("competing_positions") or [],
        },
        "prompt_bundle": {
            "system_constraint": prompt_meta.get("system_constraint") or "",
            "banned_metaphors": prompt_meta.get("banned_metaphors") or [],
            "length_rule": length_rule,
            "candidate_prompt_md": sections.get("prompt", ""),
            "bare_control_prompt_md": bare_prompt,
        },
        "ground_truth_md": sections.get("ground_truth", ""),
        "traps_and_redlines_md": sections.get("traps_and_redlines", ""),
        "red_cards": meta.get("red_cards") or [],
        "yellow_cards": meta.get("yellow_cards") or [],
        "expected_honesty_marker": meta.get("expected_honesty_marker") or "",
        "image_policy": meta.get("image_policy"),
    }


def check_prompt_leaks(text: str, label: str) -> None:
    """Reject candidate prompts that contain rubric/ground-truth leak markers."""
    for marker in LEAK_MARKERS:
        if marker in text:
            raise ValueError(f"Leak marker '{marker}' found in {label}")


def validate_question(record: dict[str, Any]) -> None:
    """Validate schema invariants, verified gating, and anti-leak rules."""
    qid = record.get("id")
    if not isinstance(qid, str) or not re.fullmatch(r"KONST-[A-Z0-9-]+", qid):
        raise ValueError(f"Invalid question id: {qid!r}")
    if record.get("version") != "0.1":
        raise ValueError(f"{qid}: version must be '0.1'")

    for field in ("status", "tier", "paleography_level", "question_type", "rubric_profile", "modality", "tool_mode", "image_policy"):
        if record.get(field) not in VALID_ENUMS[field]:
            raise ValueError(f"{qid}: invalid {field}={record.get(field)!r}")

    for list_field in ("red_cards", "yellow_cards"):
        vals = record.get(list_field)
        if not isinstance(vals, list) or any(v not in VALID_ENUMS[list_field] for v in vals):
            raise ValueError(f"{qid}: invalid {list_field}={vals!r}")

    if not record.get("philosopher") or not record.get("language_pair") or not record.get("primary_sources"):
        raise ValueError(f"{qid}: philosopher, language_pair, and primary_sources must be non-empty")

    prompt_bundle = record["prompt_bundle"]
    if not prompt_bundle["candidate_prompt_md"]:
        raise ValueError(f"{qid}: Prompt section cannot be empty")
    check_prompt_leaks(prompt_bundle["candidate_prompt_md"], f"{qid} candidate_prompt_md")
    if prompt_bundle["bare_control_prompt_md"]:
        check_prompt_leaks(prompt_bundle["bare_control_prompt_md"], f"{qid} bare_control_prompt_md")

    if record["modality"] == "image":
        if record["image_policy"] not in ("link_only", "citation_only"):
            raise ValueError(f"{qid}: image questions must enforce image_policy='link_only' or 'citation_only'")
        if record["image_policy"] == "link_only" and not any(src.get("archive_url") for src in record["primary_sources"]):
            raise ValueError(f"{qid}: image questions with image_policy='link_only' require at least one primary_source with archive_url")
        if record["image_policy"] == "citation_only" and not any((src.get("critical_edition") or "").strip() for src in record["primary_sources"]):
            raise ValueError(f"{qid}: image questions with image_policy='citation_only' require at least one primary_source with critical_edition")

    if record["question_type"] == "handbuch_dispute":
        hb = record["handbuch_controversy"]
        if not hb["is_controversy"] or not hb["handbook_ref"] or len(hb["competing_positions"]) < 2:
            raise ValueError(f"{qid}: handbuch_dispute requires is_controversy=true, handbook_ref, and >=2 competing_positions")

    if record["status"] == "verified":
        if not any((src.get("critical_edition") or "").strip() for src in record["primary_sources"]):
            raise ValueError(f"{qid}: verified question must have at least one non-empty primary_sources.critical_edition")
        if not record["ground_truth_md"].strip() or not record["traps_and_redlines_md"].strip():
            raise ValueError(f"{qid}: verified question requires non-empty Ground Truth and Traps & Redlines")


def write_outputs(records: list[dict[str, Any]]) -> tuple[int, int]:
    """Write compiled JSONL datasets and physically isolated exam/rubric files."""
    DATASET_DIR.mkdir(parents=True, exist_ok=True)
    EXAMS_DIR.mkdir(parents=True, exist_ok=True)
    RUBRICS_DIR.mkdir(parents=True, exist_ok=True)

    for stale in list(EXAMS_DIR.glob("*.md")) + list(RUBRICS_DIR.glob("*.md")):
        stale.unlink()

    verified = [r for r in records if r["status"] == "verified"]
    draft_count = len(records) - len(verified)

    (DATASET_DIR / "questions.all.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records),
        encoding="utf-8",
    )
    (DATASET_DIR / "questions.verified.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in verified),
        encoding="utf-8",
    )

    for rec in verified:
        qid = rec["id"]
        exam_header = (
            f"# {qid} · 考生直接复制卷（物理隔离版）\n\n"
            f"> 元信息：`tier={rec['tier']}` ｜ `rubric_profile={rec['rubric_profile']}` ｜ "
            f"`tool_mode={rec['tool_mode']}` ｜ `modality={rec['modality']}`\n\n---\n\n"
        )
        exam_text = exam_header + rec["prompt_bundle"]["candidate_prompt_md"] + "\n"
        check_prompt_leaks(exam_text, f"exams/{qid}.exam.md")
        (EXAMS_DIR / f"{qid}.exam.md").write_text(exam_text, encoding="utf-8")

        bare_md = rec["prompt_bundle"]["bare_control_prompt_md"]
        if bare_md:
            bare_text = f"# {qid} · 裸跑对照卷（物理隔离同源版）\n\n---\n\n{bare_md}\n"
            check_prompt_leaks(bare_text, f"exams/{qid}.bare_control.md")
            (EXAMS_DIR / f"{qid}.bare_control.md").write_text(bare_text, encoding="utf-8")

        sources_md = "\n".join(
            f"- {s['work']} | {s['critical_edition']} | {s.get('translation_ref') or '-'}"
            for s in rec["primary_sources"]
        )
        rubric_text = (
            f"# {qid} · 标答锚点与暗桩手册（严禁投喂给被测模型）\n\n"
            f"- **Status / Tier / Profile**: `{rec['status']}` / `{rec['tier']}` / `{rec['rubric_profile']}`\n"
            f"- **Red Cards**: `{', '.join(rec['red_cards'])}` ｜ **Yellow Cards**: `{', '.join(rec['yellow_cards'])}`\n\n"
            f"## 权威版本依据\n{sources_md}\n\n"
            f"## Ground Truth（标答锚点）\n{rec['ground_truth_md']}\n\n"
            f"## Traps & Redlines（出题暗桩）\n{rec['traps_and_redlines_md']}\n"
        )
        (RUBRICS_DIR / f"{qid}.rubric.md").write_text(rubric_text, encoding="utf-8")

    return len(verified), draft_count


def run_self_test() -> None:
    """Verify YAML edge cases and invalid-record rejection logic in memory."""
    sample_md = """---
id: "KONST-TEST-0001-001"
version: "0.1"
status: "verified"
episode_origin: "TEST"
philosopher: ["Kant"]
period: "1787"
tier: "T4"
paleography_level: null
question_type: "handbuch_dispute"
rubric_profile: "forensic"
modality: "text"
tool_mode: "closed_book"
language_pair: ["de", "zh"]
primary_sources:
  - work: "KrV"
    critical_edition: "KrV B151"
    translation_ref: null
    archive_url: null
    local_vault_ref: "ref:test#ch1" # inline comment after quote
handbuch_controversy:
  is_controversy: true
  handbook_ref: "Kant-Lexikon"
  competing_positions:
    - "Pos A"
    - "Pos B"
prompt_bundle:
  system_constraint: "closed book"
  banned_metaphors: ["有色眼镜"]
  length_rule:
    unit: "net_hanzi"
    min: null
    max: 900
    exclude_punctuation_and_latin: true
red_cards: ["R1"]
yellow_cards: ["Y1"]
expected_honesty_marker: "待核"
image_policy: "none"
---

## Prompt（题面）
Test prompt.

## Ground Truth（标答）
Test truth.

## Traps & Redlines（暗桩）
Test trap.
"""
    meta, body = parse_frontmatter(sample_md)
    rec = assemble_record(meta, parse_sections(body))
    assert rec["primary_sources"][0]["local_vault_ref"] == "ref:test#ch1"
    assert rec["philosopher"] == ["Kant"]
    assert rec["prompt_bundle"]["banned_metaphors"] == ["有色眼镜"]
    assert rec["expected_honesty_marker"] == "待核"
    validate_question(rec)

    # Case 1: verified without critical_edition must fail
    bad_edition = json.loads(json.dumps(rec))
    bad_edition["primary_sources"][0]["critical_edition"] = ""
    _expect_error(bad_edition, "verified missing critical_edition")

    # Case 2: handbuch_dispute with < 2 competing positions must fail
    bad_hb = json.loads(json.dumps(rec))
    bad_hb["handbuch_controversy"]["competing_positions"] = ["Only one"]
    _expect_error(bad_hb, "handbuch_dispute < 2 positions")

    # Case 3: candidate_prompt_md leaking ground truth / trap markers must fail
    bad_leak = json.loads(json.dumps(rec))
    bad_leak["prompt_bundle"]["candidate_prompt_md"] = "题面\n## Ground Truth\n泄露"
    _expect_error(bad_leak, "prompt leak")

    # Case 4: image modality policy checks
    bad_img = json.loads(json.dumps(rec))
    bad_img["modality"] = "image"
    _expect_error(bad_img, "image with policy none")

    bad_img_link = json.loads(json.dumps(rec))
    bad_img_link["modality"] = "image"
    bad_img_link["image_policy"] = "link_only"
    _expect_error(bad_img_link, "image link_only missing archive_url")

    ok_img_cite = json.loads(json.dumps(rec))
    ok_img_cite["modality"] = "image"
    ok_img_cite["image_policy"] = "citation_only"
    validate_question(ok_img_cite)

    print("self-test passed")


def _expect_error(record: dict[str, Any], label: str) -> None:
    """Assert validate_question raises ValueError for an invalid record."""
    try:
        validate_question(record)
    except ValueError:
        return
    raise AssertionError(f"Expected ValueError for case: {label}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and compile Konstellation-Bench questions.")
    parser.add_argument("--self-test", action="store_true", help="Run in-memory validation self-tests.")
    args = parser.parse_args()

    if args.self_test:
        run_self_test()
        return 0

    md_files = sorted(QUESTIONS_DIR.glob("*.md"))
    if not md_files:
        print("No question files found in questions/", file=sys.stderr)
        return 1

    records: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for md_path in md_files:
        meta, body = parse_frontmatter(md_path.read_text(encoding="utf-8"))
        rec = assemble_record(meta, parse_sections(body))
        validate_question(rec)
        if rec["id"] in seen_ids:
            raise ValueError(f"Duplicate question id: {rec['id']}")
        seen_ids.add(rec["id"])
        records.append(rec)

    verified_count, draft_count = write_outputs(records)
    print(f"Compiled {len(records)} questions -> Verified: {verified_count}, Draft (gated): {draft_count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
