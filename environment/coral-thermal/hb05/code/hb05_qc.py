# Usage: python hb05_qc.py raw/HB05_2026-11-02_Data_AST.xlsx <output_folder>
import sys, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
src, out = sys.argv[1], sys.argv[2]
d = pd.read_excel(src, sheet_name='Data'); d.columns = ['n','t','T']
d['t'] = pd.to_datetime(d['t'])
cut = pd.Timestamp('2026-05-07 13:40')
o = pd.DataFrame({
 'datetime_ast': d.t.dt.strftime('%Y-%m-%d %H:%M'),
 'datetime_utc': (d.t + pd.Timedelta(hours=4)).dt.strftime('%Y-%m-%dT%H:%MZ'),
 'temp_c': d['T'].round(3),
 'qc_flag': (d.t >= cut).map({True:1, False:4}),
})
o.to_csv(f'{out}/hb05_2026-05-07_2026-07-13_1min.csv', index=False)
g = d[d.t >= cut].set_index('t')['T']
day = g.resample('D').agg(['mean','min','max','count']).round(3).reset_index()
day.columns = ['date_ast','temp_mean_c','temp_min_c','temp_max_c','n_readings']
day['date_ast'] = day.date_ast.dt.strftime('%Y-%m-%d')
day['complete_day'] = (day.n_readings == 1440).map({True:'yes', False:'no'})
day.to_csv(f'{out}/hb05_2026-05-07_2026-07-13_daily.csv', index=False)
print(day.head(2), day.tail(2), len(day), (o.qc_flag==4).sum())
h = g.resample('h').mean()
fig, ax = plt.subplots(figsize=(10,3.6), dpi=150)
ax.plot(h.index, h.values, lw=.6, color='#0f6b72', alpha=.5, label='Hourly mean')
dd = g.resample('D').mean(); ax.plot(dd.index, dd.values, lw=1.8, color='#15232a', label='Daily mean')
ax.axvspan(pd.Timestamp('2026-07-13 04:37'), pd.Timestamp('2026-11-02'), color='#b5791f', alpha=.15, label='Not recorded (logger memory full)')
ax.set_xlim(pd.Timestamp('2026-05-01'), pd.Timestamp('2026-11-05'))
ax.set_ylabel('°C'); ax.set_title('HB05, Soufrière Pinnacles coral tree: in-situ temperature (1-min logger, AST)', fontsize=10, loc='left')
for s in ['top','right']: ax.spines[s].set_visible(False)
ax.grid(axis='y', alpha=.3); ax.legend(frameon=False, fontsize=8, loc='lower right')
fig.tight_layout(); fig.savefig(f'{out}/preview.png')
