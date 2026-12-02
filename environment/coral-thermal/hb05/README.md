# HB05 coral tree temperature logger, Soufrière Pinnacles

**Catalog ID:** ENV-COR-001
**Access:** Public
**Contact:** J. Jacob Levenson, Oceans Forward, Jlevenson@oceansforward.org

![HB05 temperature, May to July 2026](preview.png)

## What this is
In-situ seawater temperature at the HB05 coral restoration tree on the Soufrière Pinnacles, inside the Soufrière–Scotts Head Marine Reserve. Recorded every minute to track thermal stress on the restoration corals.

## Coverage
- **When:** 2026-05-07 13:40 to 2026-07-13 04:37 AST (logger retrieved 2026-11-02)
- **Where:** HB05 coral tree, Soufrière Pinnacles, Soufrière–Scotts Head Marine Reserve, Dominica

## How it was collected
Onset HOBO MX2203 TidbiT temperature logger, serial 21729952, deployment 10, mounted on the HB05 coral tree. Logging interval 1 minute. Configured 2026-05-07 13:20 AST with HOBOconnect 2.11.1, set to stop when memory fills.

## Files
| File | What it contains |
|------|------------------|
| `hb05_2026-05-07_2026-07-13_1min.csv` | Every reading (95,957), with QC flag |
| `hb05_2026-05-07_2026-07-13_daily.csv` | Daily mean, minimum and maximum from good readings |
| `preview.png` | Quick-look chart |
| `raw/HB05_2026-11-02_Data_AST.xlsx` | Unedited HOBOconnect export (Data, Events and Details sheets) |
| `code/hb05_qc.py` | Script that makes the CSVs and chart from the raw export |

## Columns
**1-minute file**
| Column | Meaning | Units |
|--------|---------|-------|
| `datetime_ast` | Reading time, Atlantic Standard Time (UTC−4, no daylight saving) | YYYY-MM-DD HH:MM |
| `datetime_utc` | Reading time in UTC | ISO 8601 |
| `temp_c` | Water temperature | °C |
| `qc_flag` | 1 = good, 4 = bad (see Quality control) | |

**Daily file**
| Column | Meaning | Units |
|--------|---------|-------|
| `date_ast` | Day, AST | YYYY-MM-DD |
| `temp_mean_c`, `temp_min_c`, `temp_max_c` | Daily mean, minimum, maximum of good readings | °C |
| `n_readings` | Good readings that day (1,440 = full day) | count |
| `complete_day` | `yes` if the day has all 1,440 readings | |

## Quality control
- The first 19 readings (13:21–13:39 AST on 7 May) were taken in air or while the logger settled after deployment (up to 32.9 °C). They are flagged 4 and left out of the daily file.
- No gaps: every interval is exactly 1 minute. No step changes larger than 0.3 °C between readings.
- The first (7 May) and last (13 July) days are partial; see `complete_day`.
- **Known problem:** the logger filled its memory on 13 July 2026 and stopped. Nothing was recorded from 13 July to retrieval on 2 November, which covers the warmest part of the year. Future deployments should log every 10–15 minutes.
- Degree heating weeks and the satellite SST comparison are not included yet.

## Where the raw data lives
In this folder (`raw/`).

## How to cite
Oceans Forward (2026). HB05 coral tree temperature logger, Soufrière Pinnacles. Oceans Forward Dominica Data Hub. https://github.com/Jlevenson/Dominica-Data

## Change log
- 2026-12-02 First version: deployment 10 (7 May to 13 July 2026).
