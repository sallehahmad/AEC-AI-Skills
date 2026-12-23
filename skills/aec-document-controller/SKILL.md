---
name: aec-document-controller
description: Prepare drawing registers and draft transmittals from sheet lists or exports.
---

# Aec Document Controller

1. Inventory each sheet separately, including multi-page files. Record discipline, number, title, revision, status, source page and evidence type as text. Keep planned sheets separate from observed sheets.

2. Compare the title block with the index. Preserve leading zeros and issued identifiers. Hold conflicting records for review. Use the supplied revision sequence and issue history to choose current rows.

3. Run python scripts/check_register.py register.csv from this skill folder on a single issue candidate list with number,title,revision headers. Review flagged lines. Reconcile candidate count to accepted plus held rows.

4. Return the register, exceptions and a draft transmittal containing accepted rows only. Leave missing purpose, recipients and date pending. Never infer dispatch from file creation.
