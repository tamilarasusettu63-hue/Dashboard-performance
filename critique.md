# Dashboard critique: before and after

Same made-up data (6 months, 6 regions, 8 product groups, Rs 424 lakh revenue) drawn twice. Audience: a sales manager who must decide where to focus next quarter.

| Before | After |
|---|---|
| ![before](before-dashboard.png) | ![after](after-dashboard.png) |

## What is wrong with the "before" dashboard, and the fix

| # | Problem | Why it matters | Fix in the "after" version |
|---|---|---|---|
| 1 | Title is just "Dashboard" | The reader has to find the message alone | Headline states the answer: revenue Rs 4.24 crore, 106% of target, South and West bring half |
| 2 | KPI cards have short labels ("rev", "ord"), no units, and two meaningless numbers (17, 3.2) | Nobody knows what they mean or if they are good | 4 clear cards with units, and one shows progress against target |
| 3 | Monthly bars start at 60, not 0 | June looks about 11 times taller than January (23 vs 2 units above the axis) when it is really 34% higher (83 vs 62) | Line chart with a zero baseline, value labels and one annotation |
| 4 | Rainbow colours with no meaning | Colour should carry information. Here it only decorates, and it is hard for colour-blind readers | One strong colour for the message and grey for everything else |
| 5 | Dual-axis line chart, legend on top of the data (and only one series named) | Two axes make lines look related when the scale was chosen by the designer. Both series rise together, so the second adds little | One series per chart. Orders are shown as a card instead |
| 6 | Pie chart with 8 rainbow slices and no percentages | People cannot compare angles of similar size | Sorted horizontal bars with values and percentages (used for regions) |
| 7 | Chart titles like "Data", "Regions", "Other" | Titles should say the message | Titles say the finding: "June is the best month", "South and West = 50%" |
| 8 | Scatter chart called "Other" with no axis labels | No purpose, no question answered | Removed |
| 9 | Heavy black gridlines, grey background, tiny 6 pt text | Clutter hides the data. Small text is unreadable | No gridlines, white background, 10 to 18 pt text, direct value labels |
| 10 | No date range, units, source or target | The reader cannot trust or interpret the numbers | Subtitle says: sample data, Jan to Jun 2026, Rs lakh, target assumed |
| 11 | Six charts of equal size | No order of importance | Message first, then KPIs, then 2 charts that support it |

## Scorecard (my own judgement, 1 = poor, 5 = excellent)
| Criterion | Before | After |
|---|---|---|
| Clear message | 1 | 5 |
| Right chart type | 2 | 4 |
| Honest axes | 1 | 5 |
| Colour used with purpose | 1 | 5 |
| Low clutter | 2 | 5 |
| Labels and units | 1 | 4 |
| Layout and hierarchy | 1 | 4 |
| Context (date, target, source) | 1 | 4 |
| Accessible (contrast, text size, colour-blind safe) | 1 | 4 |
| Fits the audience | 1 | 4 |
| **Total (out of 50)** | **12** | **44** |

## What the "after" version still lacks
- Only 2 charts, so product categories are not shown. A slicer or a second page could add them.
- No interactivity (filters, drill-down). A static image cannot do this, but Power BI or Tableau can.
- Target is shown only for the total, not by month or region.
- Made-up data, so the story is an example, not a real finding.
