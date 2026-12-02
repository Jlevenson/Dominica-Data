# Usage: python bruv_ctd_qc.py raw/merged_bruv_ctd_data.xlsx <output_folder>
import sys, pandas as pd
src, out = sys.argv[1], sys.argv[2]
d = pd.read_excel(src)
d['start'] = pd.to_datetime(d.deployment_date.dt.strftime('%Y-%m-%d') + ' ' + d.deployment_time.astype(str))
d['end'] = pd.to_datetime(d.retrieval_date.dt.strftime('%Y-%m-%d') + ' ' + d.retrieval_time.astype(str))
d['datetime'] = pd.to_datetime(d.date.dt.strftime('%Y-%m-%d') + ' ' + d.time.astype(str))
d = d.sort_values('datetime').reset_index(drop=True)
starts = sorted(d.start.unique())
d['deployment_id'] = d.start.map({s: f'BRUV-2026-{i+1:02d}' for i, s in enumerate(starts)})
# QC: 4 = conductivity cell dry (salinity invalid); 3 = descent/ascent, not on the bottom; 1 = good
med = d.groupby('deployment_id').depth_m.transform('median')
off = (d.depth_m - med).abs() > (0.01 * med).clip(lower=1)
d['qc_flag'] = 1
d.loc[off, 'qc_flag'] = 3
d.loc[(d.conduct_m_s_cm < 1) | (d.salinity_psu < 30), 'qc_flag'] = 4
cols = ['deployment_id','rec_id','datetime','depth_m','temp_c','salinity_psu','conduct_m_s_cm','velocity_m_sec','qc_flag']
o = d[cols].copy(); o['datetime'] = o.datetime.dt.strftime('%Y-%m-%d %H:%M')
o.to_csv(f'{out}/bruv_ctd_2026.csv', index=False)
g = d[d.qc_flag == 1].groupby('deployment_id')
s = pd.DataFrame({
 'deployment_start': d.groupby('deployment_id').start.first().dt.strftime('%Y-%m-%d %H:%M'),
 'retrieval': d.groupby('deployment_id').end.first().dt.strftime('%Y-%m-%d %H:%M'),
 'duration_hrs': d.groupby('deployment_id').deployment_time_hrs.first().round(2),
 'n_ctd_records': d.groupby('deployment_id').size(),
 'n_on_bottom': g.size(),
 'bottom_depth_m': g.depth_m.median().round(1),
 'bottom_temp_mean_c': g.temp_c.mean().round(2),
 'bottom_temp_min_c': g.temp_c.min().round(2),
 'bottom_temp_max_c': g.temp_c.max().round(2),
 'bottom_salinity_psu': g.salinity_psu.median().round(2),
 'site': '', 'latitude': '', 'longitude': '', 'video_annotated': '',
})
s.reset_index().to_csv(f'{out}/bruv_deployments_2026.csv', index=False)
print(s.to_string()); print(o.qc_flag.value_counts().to_string())
