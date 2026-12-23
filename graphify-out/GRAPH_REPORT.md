# Graph Report - icrc  (2026-12-23)

## Corpus Check
- 18 files · ~24,851 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 4, .spec 1, .bat 1)

## Summary
- 388 nodes · 864 edges · 15 communities
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 19 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b159c9bb`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- progress_tracker.js
- pm_db.py
- project.js
- docx_filler_wad.py
- progress_export.py
- html-to-image.js
- _Cursor
- wad.js
- boq_import.py
- ICRC Contract Generator
- number-to-words.js
- progress_tracker_projects.js
- app.py
- job_order.js

## God Nodes (most connected - your core abstractions)
1. `_connect()` - 40 edges
2. `e()` - 25 edges
3. `n()` - 25 edges
4. `api()` - 17 edges
5. `renderBoard()` - 16 edges
6. `startEditItem()` - 14 edges
7. `o()` - 13 edges
8. `startEditWeek()` - 11 edges
9. `_Cursor` - 10 edges
10. `_Conn` - 10 edges

## Surprising Connections (you probably didn't know these)
- `api_create_column()` --calls--> `create_column()`  [EXTRACTED]
  app.py → core/pm_db.py
- `api_reorder_columns()` --calls--> `reorder_columns()`  [EXTRACTED]
  app.py → core/pm_db.py
- `api_rename_column()` --calls--> `rename_column()`  [EXTRACTED]
  app.py → core/pm_db.py
- `api_delete_column()` --calls--> `delete_column()`  [EXTRACTED]
  app.py → core/pm_db.py
- `api_create_task()` --calls--> `create_task()`  [EXTRACTED]
  app.py → core/pm_db.py

## Import Cycles
- None detected.

## Communities (15 total, 0 thin omitted)

### Community 0 - "progress_tracker.js"
Cohesion: 0.10
Nodes (51): addItem(), addWeek(), api(), applyHiddenWeeks(), buildCategoryCard(), buildMeter(), buildWeekCell(), closeSubcategoryModal() (+43 more)

### Community 1 - "pm_db.py"
Cohesion: 0.06
Nodes (60): _attach_custom_fields(), _attach_progress_entries(), _checkout(), _Conn, _connect(), create_column(), create_custom_field(), create_field_row() (+52 more)

### Community 2 - "project.js"
Cohesion: 0.14
Nodes (34): addPaymentRow(), addTask(), api(), closeModal(), computePaymentTotals(), createColumn(), createFieldEl(), createFieldRowEl() (+26 more)

### Community 3 - "docx_filler_wad.py"
Cohesion: 0.11
Nodes (31): fill_template(), prepare_replacements(), Fills bracketed placeholders (e.g. ``[Contractor Name]``) in the Contract for…, Normalizes raw request data into the final placeholder -> text map used for…, Fills the Contract for Works template with the given data and writes the result…, _fill_extra_swa_rows(), fill_template_wad(), _is_staff_per_diem() (+23 more)

### Community 5 - "progress_export.py"
Cohesion: 0.23
Nodes (19): BytesIO, _build_category_card(), _build_category_cards_grid(), build_excel(), _build_meter(), _build_overall_card(), build_pdf(), _build_subcategory_row() (+11 more)

### Community 6 - "html-to-image.js"
Cohesion: 0.27
Nodes (29): a(), B(), c(), d(), e(), a(), c(), u() (+21 more)

### Community 7 - "_Cursor"
Cohesion: 0.16
Nodes (5): _Cursor, Mimics sqlite3.Row: supports both row[0] and row["col"], and dict(row) (via the…, Wraps a psycopg2 cursor: translates sqlite's `?` placeholders to `%s`, and…, _Row, tuple

### Community 8 - "wad.js"
Cohesion: 0.23
Nodes (9): addEntryBtn, addEntryRow(), applyPerDiemRule(), entriesContainer, entryRows(), entryTemplate, limitNote, updateAddButtonState() (+1 more)

### Community 9 - "boq_import.py"
Cohesion: 0.53
Nodes (5): parse(), Parses a Consolidated BOQ workbook (.xlsx) into the rows needed to populate a…, Returns (week_labels, rows) — week_labels is always empty. Raises ValueError if…, _text(), _to_float()

### Community 10 - "ICRC Contract Generator"
Cohesion: 0.25
Nodes (7): Building the standalone Windows executable, Deploying (Lightsail + GitHub Actions), Features, ICRC Contract Generator, Project layout, Running locally, Running with Docker

### Community 11 - "number-to-words.js"
Cohesion: 0.39
Nodes (7): chunkToWords(), formatMoneyInput(), formatWithApostrophes(), numberToWords(), ONES, parseAmount(), TENS

### Community 12 - "progress_tracker_projects.js"
Cohesion: 0.50
Nodes (7): api(), buildMeter(), buildProjectCard(), init(), renderAddProjectControl(), renderProjects(), severityFor()

### Community 16 - "app.py"
Cohesion: 0.05
Nodes (67): after_request, api_create_column(), api_create_custom_field(), api_create_field_row(), api_create_payment_row(), api_create_progress_item(), api_create_progress_project(), api_create_progress_week() (+59 more)

### Community 17 - "job_order.js"
Cohesion: 0.22
Nodes (10): el(), exec(), fileIcon(), recipients(), render(), renderAttachments(), renderRecipients(), showMessage() (+2 more)

## Knowledge Gaps
- **12 isolated node(s):** `ONES`, `TENS`, `entriesContainer`, `entryTemplate`, `addEntryBtn` (+7 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 79 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_Cursor` connect `_Cursor` to `pm_db.py`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Why does `_Row` connect `_Cursor` to `pm_db.py`?**
  _High betweenness centrality (0.015) - this node is a cross-community bridge._
- **Why does `_connect()` connect `pm_db.py` to `app.py`?**
  _High betweenness centrality (0.015) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `e()` (e.g. with `g()` and `x()`) actually correct?**
  _`e()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Are the 2 inferred relationships involving `n()` (e.g. with `g()` and `s()`) actually correct?**
  _`n()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ONES`, `TENS`, `entriesContainer` to the rest of the system?**
  _12 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `progress_tracker.js` be split into smaller, more focused modules?**
  _Cohesion score 0.10304789550072568 - nodes in this community are weakly interconnected._