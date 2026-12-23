"""Parses a Consolidated BOQ workbook (.xlsx) into the rows needed to
populate a project's progress tracker.

Expected layout (first sheet):
  - A few title rows (Project:, Location:, ...) above the header — skipped.
  - Header row: Item | Item Description | Unit | Suggested Quantity |
    Unit Cost | Total Cost. Found by its first two cells, not its position.
  - Category rows (bare-letter code, e.g. "B") and subcategory rows (e.g.
    "B1") leave Unit and Suggested Quantity blank — that blank-ness is what
    marks a row as a header rather than a leaf item.
  - An item whose description spans several rows has its Item cell merged
    down over them; those extra rows are folded into its description.
  - A "TOTAL, PHP" row ends the table; everything below it (the per-category
    summary) is ignored.

% Project Cost isn't in the BOQ, so each item's is its Total Cost as a share
of the grand total (0 everywhere while the BOQ is still blank). The BOQ has
no weeks either — those are added in the tracker afterwards.
"""

from __future__ import annotations

import io
import re

from openpyxl import load_workbook

LEVEL_CATEGORY = 0
LEVEL_SUBCATEGORY = 1
LEVEL_ITEM = 2

_BARE_LETTER_CODE_RE = re.compile(r"^[A-Za-z]+$")
_HEADER_SCAN_ROWS = 30


def _text(value) -> str:
    return "" if value is None else str(value).strip()


def _to_float(value) -> float | None:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    try:
        return float(_text(value).replace(",", ""))
    except ValueError:
        return None


def parse(data: bytes) -> tuple[list[str], list[dict]]:
    """Returns (week_labels, rows) — week_labels is always empty. Raises
    ValueError if the file isn't a readable workbook or has no BOQ header."""
    try:
        # data_only: formula cells (Total Cost = D*E) come back as their last
        # computed value rather than the formula text.
        ws = load_workbook(io.BytesIO(data), data_only=True).worksheets[0]
    except Exception as exc:
        raise ValueError("Could not read the file as an Excel workbook (.xlsx)") from exc

    header_row = next(
        (
            r for r in range(1, min(ws.max_row, _HEADER_SCAN_ROWS) + 1)
            if _text(ws.cell(r, 1).value).lower() == "item"
            and _text(ws.cell(r, 2).value).lower().startswith("item description")
        ),
        None,
    )
    if header_row is None:
        raise ValueError('No "Item / Item Description" header row found')

    # Row -> anchor row, for rows under a vertically merged Item cell.
    continuation_of = {}
    for rng in ws.merged_cells.ranges:
        if rng.min_col == 1 and rng.max_row > rng.min_row:
            for r in range(rng.min_row + 1, rng.max_row + 1):
                continuation_of[r] = rng.min_row

    raw_rows = []
    by_sheet_row = {}
    for r, cells in enumerate(ws.iter_rows(min_row=header_row + 1, max_col=6, values_only=True), start=header_row + 1):
        code, description, unit, quantity, unit_cost, total_cost = cells
        code, description, unit = _text(code), _text(description), _text(unit)

        if not code and (description.upper().startswith("TOTAL") or unit.upper().startswith("TOTAL")):
            break

        anchor = by_sheet_row.get(continuation_of.get(r))
        if anchor is not None:
            if description:
                anchor["description"] += "\n" + description
            continue

        quantity = _to_float(quantity)
        if not any([code, description, unit]) and quantity is None:
            continue

        total = _to_float(total_cost)
        if total is None:
            unit_cost = _to_float(unit_cost)
            total = quantity * unit_cost if quantity is not None and unit_cost is not None else 0.0

        raw = {"code": code, "description": description, "unit": unit, "quantity": quantity, "total": total}
        raw_rows.append(raw)
        by_sheet_row[r] = raw

    if not raw_rows:
        raise ValueError("No BOQ rows found under the header")

    leaves = [raw for raw in raw_rows if raw["unit"] or raw["quantity"] is not None]
    grand_total = sum(raw["total"] for raw in leaves)

    rows = []
    last_header_code = ""
    blank_code_counter = 0
    for raw in raw_rows:
        is_leaf = bool(raw["unit"]) or raw["quantity"] is not None
        code = raw["code"]

        if not is_leaf:
            level = LEVEL_CATEGORY if _BARE_LETTER_CODE_RE.match(code) else LEVEL_SUBCATEGORY
            if code:
                last_header_code = code
            blank_code_counter = 0
        else:
            level = LEVEL_ITEM
            if not code:
                blank_code_counter += 1
                code = f"{last_header_code}.{blank_code_counter}" if last_header_code else f"item-{blank_code_counter}"

        rows.append(
            {
                "code": code,
                "description": raw["description"],
                "unit": raw["unit"] if is_leaf else "",
                "suggested_quantity": (raw["quantity"] or 0) if is_leaf else 0,
                "project_cost_percent": raw["total"] / grand_total * 100 if is_leaf and grand_total else 0,
                "level": level,
                "week_values": [],
            }
        )

    return [], rows


if __name__ == "__main__":
    # Self-check: python -m core.boq_import
    from openpyxl import Workbook

    wb = Workbook()
    ws = wb.active
    ws.append(["Project:", "Test"])
    ws.append([])
    ws.append(["Item", "Item Description", "Unit", "Suggested Quantity", "Unit Cost (PHP)", "Total Cost (PHP)"])
    ws.append(["A", "GENERAL"])
    ws.append(["A1", "Mobilization", "lump sum", 1, 300, 300])
    ws.append(["B", "POWER"])
    ws.append(["B1", "Electrical Works: long scope text"])
    ws.append(["B1.1", "PP-MDP", "set", 1, 100, None])  # no cached total -> D*E
    ws.append([None, "Main: 100AT"])
    ws.append([None, "Branch: 60AT"])
    ws.merge_cells("A8:A10")
    ws.append([None, None, "TOTAL, PHP", None, None, 400])
    ws.append(["A", "GENERAL", 300])  # summary block — must be ignored
    buf = io.BytesIO()
    wb.save(buf)

    weeks, rows = parse(buf.getvalue())
    assert weeks == []
    assert [(r["code"], r["level"]) for r in rows] == [
        ("A", 0), ("A1", 2), ("B", 0), ("B1", 1), ("B1.1", 2)
    ], rows
    assert rows[4]["description"] == "PP-MDP\nMain: 100AT\nBranch: 60AT"
    assert rows[1]["project_cost_percent"] == 75 and rows[4]["project_cost_percent"] == 25
    assert rows[3]["unit"] == "" and rows[3]["suggested_quantity"] == 0

    for bad in (b"not a workbook", b""):
        try:
            parse(bad)
            raise AssertionError("expected ValueError")
        except ValueError:
            pass
    print("ok")
