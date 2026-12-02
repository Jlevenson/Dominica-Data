# BRUV deployment log and CTD record, 2026

**Catalog ID:** ENV-BRV-001
**Access:** Public
**Contact:** J. Jacob Levenson, Oceans Forward, Jlevenson@oceansforward.org (data compiled by Derrick Theophille)

## What this is
A log of Oceans Forward's 2026 baited remote underwater video (BRUV) deployments off Dominica, with the water conditions the CTD on each BRUV frame recorded while it sat on the bottom. The videos themselves are ENV-BRV-002 (Google Drive).

## Coverage
- **When:** 15 June to 29 July 2026, 7 deployments
- **Where:** Dominica, 7 m to 374 m depth. Site names and coordinates are still to be added (see below).

## How it was collected
A CTD mounted on the BRUV frame recorded depth, temperature, salinity, conductivity and sound velocity every 2 minutes from deployment to retrieval. Deployments lasted 2.2 to 12.4 hours; two ran overnight. The CTD files from all deployments were merged into one spreadsheet (`raw/merged_bruv_ctd_data.xlsx`).

## Files
| File | What it contains |
|------|------------------|
| `bruv_deployments_2026.csv` | One row per deployment: times, duration, bottom depth and bottom conditions |
| `bruv_ctd_2026.csv` | Every CTD record (1,184), with deployment ID and QC flag |
| `raw/merged_bruv_ctd_data.xlsx` | The merged spreadsheet as received |
| `code/bruv_ctd_qc.py` | Script that makes both CSVs from the raw file |

## Deployments
| ID | Start | Hours | Bottom depth (m) | Bottom temp, mean (°C) |
|----|-------|-------|------------------|------------------------|
| BRUV-2026-01 | 2026-06-15 12:29 | 3.9 | 6.6 | 28.25 |
| BRUV-2026-02 | 2026-06-16 14:45 | 2.2 | 34.8 | 28.18 |
| BRUV-2026-03 | 2026-07-03 13:17 | 3.5 | 204.7 | 22.09 |
| BRUV-2026-04 | 2026-07-10 18:19 | 11.9 | 89.3 | 26.87 |
| BRUV-2026-05 | 2026-07-17 17:50 | 12.4 | 144.1 | 24.63 |
| BRUV-2026-06 | 2026-07-25 12:00 | 2.6 | 373.8 | 13.26 |
| BRUV-2026-07 | 2026-07-29 14:32 | 2.9 | 216.3 | 18.45 |

## Columns
**Deployment log** (`bruv_deployments_2026.csv`)
| Column | Meaning | Units |
|--------|---------|-------|
| `deployment_id` | BRUV-2026-01 to -07, in date order | |
| `deployment_start`, `retrieval` | Frame in the water / back on deck, as recorded | YYYY-MM-DD HH:MM |
| `duration_hrs` | Time in the water | hours |
| `n_ctd_records`, `n_on_bottom` | CTD records in total, and those flagged good | count |
| `bottom_depth_m` | Median depth of good records | m |
| `bottom_temp_mean_c`, `_min_c`, `_max_c` | Bottom temperature from good records | °C |
| `bottom_salinity_psu` | Median salinity of good records | PSU |
| `site`, `latitude`, `longitude`, `video_annotated` | Empty for now, to be filled in | |

**CTD record** (`bruv_ctd_2026.csv`)
| Column | Meaning | Units |
|--------|---------|-------|
| `deployment_id` | Deployment | |
| `rec_id` | Record number from the merged file | |
| `datetime` | Record time, as recorded | YYYY-MM-DD HH:MM |
| `depth_m` | Depth | m |
| `temp_c` | Temperature | °C |
| `salinity_psu` | Salinity | PSU |
| `conduct_m_s_cm` | Conductivity | mS/cm |
| `velocity_m_sec` | Sound velocity | m/s |
| `qc_flag` | 1 = good (on the bottom), 3 = descending or ascending, 4 = salinity invalid | |

## Quality control
- **Flag 4 (9 records):** conductivity below 1 mS/cm or salinity below 30 PSU. The conductivity cell was dry or not yet flushed: at the surface before descent or after recovery. Temperature and depth in these rows may still be usable.
- **Flag 3 (17 records):** more than 1 m (or 1% of depth, whichever is larger) away from the deployment's median depth, so the frame was still descending or already coming up.
- The first good records of BRUV-2026-01 read up to 30.1 °C while the sensor cooled to ambient; the bottom maximum for that deployment is inflated by this.
- **Known gaps:** no site names, coordinates or video annotation status yet. Times are as recorded on the CTD; the time zone is not stated in the source (assumed local, AST).

## Where the raw data lives
`raw/` in this folder. The source spreadsheet is in Oceans Forward's Google Drive. Videos: ENV-BRV-002.

## How to cite
Oceans Forward (2026). BRUV deployment log and CTD record, 2026. Oceans Forward Dominica Data Hub. https://github.com/Jlevenson/Dominica-Data

## Change log
- 2026-12-02 First version: 7 deployments, June to July 2026.
