---
name: aec-project-manager
description: Manage architecture, civil, structural, M&E and process projects from design to handover. Use for a work programme, two-week lookahead, delay recovery, progress S-curves, cost and cash-flow reviews, or professional client reports and coordination meetings.
---

# Construction project management

Deliver the requested component first. For a full review, issue one coordinated pack using the same status date, programme revision and approved scope throughout. Keep client data and outputs outside the skill folder.

## Establish the record

Read the latest approved baseline, updates, contract milestones, working calendars, drawing and submission registers, procurement log, site records, BQ and cost ledger as available. List source, revision, cut-off and authority. Flag conflicting revisions. Ask only for missing decisions that change the result. Mark provisional dates and quantities as assumptions and unknowns as TBC. Exclude estimated drawing counts from earned progress until scope and weights are agreed.

## Work programme

The two sample CSVs represent separate fictional projects. Copy assets/programme.csv as a starting schema. Replace all examples. Break down by zone, discipline and deliverable. Include design freeze, interdisciplinary clearance, authority review, long-lead orders, construction, inspections, testing and handover as applicable. Link drawing numbers and revisions to the work they release. Distinguish submitted, accepted and released for construction.

- Set an accountable owner, measurable completion rule and calendar per activity. Estimate working duration from remaining quantity divided by verified daily crew output, rounded up. Include review cycles and resource limits.
- Preserve baseline dates. Record actual starts and finishes only with evidence through cut-off. Schedule unfinished work from the next available shift after cut-off, respecting predecessors, approved lags, access, holidays and crew availability. Flag out-of-sequence starts.
- Check duplicate IDs, missing predecessors, cycles, open ends, impossible dates and double-booked crews. For simple finish-to-start logic, start after the latest predecessor finish. Work backwards from required completion using the earliest successor start to find latest finishes. Report working-day float and milestone variance separately. For complex calendars or relationship types use verified scheduling software or label criticality unverified.

## Two-week lookahead

Default to the next 14 calendar days after cut-off. Print both seven-day date ranges. Include overdue unfinished activities, carry-over work and any forecast interval overlapping the window. Show workdays only for production. Include advance decisions needed now for later deliveries.

For each week show ID, area, planned quantity and unit, crew, start and finish, predecessor, drawing release, material, access, permit and inspection status. Separate ready work from blocked and unverified work. Give each constraint an owner, clearance deadline and escalation contact. Check weekly quantities against remaining scope and capacity. At the next review calculate commitments met on time / commitments due and record reasons for misses.

## Recover delay

Trace each slippage to an event, dated evidence, affected logic and downstream milestone. Separate local delay from project delay. Compare current forecast with at least two feasible options such as releasing an independent zone, expediting review or adding a qualified crew. Recalculate the network including competing paths and crew limits for each option. Show revised finish, days regained against current forecast, remaining gap to baseline, incremental cost, dependencies, risk and approval deadline. Never add overlapping savings or bypass inspections. Recommend one option with a fallback trigger. Keep recovery proposals separate from approved changes. Flag potential notices for contract review without assuming entitlement.

## Progress and S-curve

Use fixed approved weights totalling 100%. For each period sum activity weight multiplied by cumulative accepted fraction. Use time-phased baseline quantities for plan and verified measurements for actual. Use agreed gates for design work. For example, with a 20% weight, 50% acceptance earns 10 percentage points. Track scope changes in a revision log.

Prepare a copy of assets/progress.csv with cumulative percentages from 0 to 100, in date order. Include the cut-off row with both actual and forecast equal. Leave future actuals and earlier forecasts blank. Run from this folder with Python 3.10+ and a new output path.

    python scripts/curve.py assets/progress.csv 2027-01-15 report.html

Read the chart and table together. Report actual minus plan in percentage points, trend and forecast completion. Use the programme for days of delay. Explain corrections to cumulative values before plotting a restated series.

## Commercial review

Use the agreed currency and tax basis. Reconcile each cost code to original budget plus approved changes. Show pending variations separately. Forecast final cost as incurred cost including accruals plus unpaid commitments for future work plus uncommitted remaining estimate. Exclude any amount already incurred from remaining commitments. Report budget less forecast, positive for headroom. Reconcile totals to the ledger.

Track applications, certifications, retention, payments and overdue balances by due date. Forecast weekly closing cash as opening cash plus expected receipts less disbursements. Carry closing forward and flag the first shortfall. Keep client receipts separate from contractor costs. Only with a common cost-loaded baseline calculate SPI = earned value / planned value and CPI = earned value / actual cost. Mark zero or unknown denominators unavailable.

## Professional reporting

Lead with the decision needed, decision maker, deadline and impact of inaction. Summarize milestones, variance, financial exposure and next fortnight in one page. Attach supporting schedules and evidence. For meetings record decisions separately from proposals, then action ID, owner, due date and close-out evidence. For disputed events use neutral chronology, cite records and separate facts from assessment. Prepare correspondence as a draft for approval. Check every date, amount and action against the underlying logs before issue.
