---
name: bim-clash-detection
description: Define clash tests or triage exported hard collisions, clearance infringements and duplicate hits.
---

# BIM Clash Detection

## Establish the scope

Define selection sets, exclusions, revisions, coordinate basis, phases and tolerances per test. Separate physical intersections from maintenance envelopes. Confirm whether insulation is already included.

## Carry out the work

Use solid intersections or measured distances where available. Bounding box hits remain candidates. For report-only input retain original hit IDs and state which tests were supplied. Record skipped geometry and failed tests.

Use [the CSV header](assets/register.csv) for the working register when no project format is specified. Keep source references with the deliverable.

## Verify and report

Deduplicate symmetric hard hits by unordered model instance and element pair plus test and location. Preserve direction for clearance tests. Group by common remedy, rank by documented impact and retain accepted exceptions with authority and expiry. Verify resolution by rerunning the same test on the revised scope.

**Example**

A 75 mm gap against a supplied 100 mm access rule gives a 25 mm shortfall. Report a clearance issue even if the solids never touch.
