---
name: architectural-bq-generator
description: Build preliminary architectural bills of quantities from dimensioned drawings, schedules or model exports, showing the working for every item. Use when asked for a BQ, BOQ, taking-off, quantity schedule, finishes quantities or a quantity check of an existing bill.
---

# Architectural BQ generator

Produce quantities that a quantity surveyor can check line by line. The result is a preliminary bill. It is not a priced tender document and does not replace a quantity surveyor's measurement.

## Establish the basis

- Confirm the drawing issue, the scope and the method of measurement named in the contract, for example SMM2 in Malaysia. Apply only rules you can read in the supplied document. If none is available, state the rules used as assumptions.
- Decide gross or net, how small openings are treated, and whether laps, waste and working space are excluded.
- Choose one governing source per item. Count doors from the schedule or the plan, not both, then use the other as a check.

## Take off the quantities

1. Split by trade, then by location. Number the items so that every quantity can be traced back to a drawing and revision.
2. Record count x length x width x height, then the deduction, then the net. Keep the working visible.
3. Measure each wall face separately for plaster, paint and tiles. Reveals, soffits and sills are separate items where the rules require them.
4. Check centreline against internal dimensions at corners. Using external lengths for all four walls counts each corner twice.
5. Keep nr, m, m2 and m3 apart. Never add across units.
6. Show waste separately and only when requested.

| Trade | Commonly missed |
| --- | --- |
| Walls | Height to the slab or beam soffit, not the ceiling. Stiffeners, lintels and damp-proof course. |
| Floors | Falls, screeds, thresholds, skirting and changes of finish at doors. |
| Ceilings | Bulkheads, access panels, shadow gaps and insulation above. |
| Doors and windows | Frames, ironmongery, glazing, sealant and fire-rated sets. |
| Roof | Slope area rather than plan area, flashings, gutters and upstands. |
| External | Aprons, drains, ramps, handrails and making good. |

## Calculate

Copy [the example dimension sheet](assets/example.csv) and replace the invented rows. The unit decides how many dimensions are needed: `nr` none, `m` one, `m2` two, `m3` three. From this folder, with Python 3.10 or later:

```sh
python scripts/bq.py assets/example.csv
python scripts/bq.py assets/example.csv --totals
```

The first command shows the working for each row. The second gives one total per item, rounded after adding. The tool rejects missing sources, wrong dimensions, deductions larger than the gross quantity, and items whose unit or description changes between rows. Discard any output if it reports an error.

## Check before delivery

- Recalculate one typical item and one irregular item by hand from the drawing.
- Compare floor finish area with the room schedule, and ceiling area with floor area. Explain the difference.
- Compare door and window counts with the schedule.
- Divide wall area by floor area and look again at anything unusual for the building type.

## Deliver

Return the bill (item, description, unit, quantity), the dimension sheet with its working, and a list of assumptions, exclusions and provisional items. Leave rates blank unless they are supplied. Mark an unsupported quantity as TBC with the missing information. Do not fill it with an estimate.

**Example**

Wall W1 in Bedroom 1: 1 x 6.00 x 3.00 = 18.00 m2 gross, less one window of 2.00 m2, gives 16.00 m2 net. Whether that window is deducted depends on the measurement rule, so name the rule beside the item.
