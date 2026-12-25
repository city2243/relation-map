import duckdb
c=duckdb.connect()
for t in ['companies','company_main_customers','affiliated_entities','company_major_shareholders','company_cross_shareholdings','company_segments']:
    f=f"'/tmp/claude-0/s/701532693709/scratchpad/jp_raw/{t}.parquet'"
    d=c.execute(f"describe select * from {f}").fetchall()
    print('==',t,c.execute(f"select count(*) from {f}").fetchone()[0],[x[0] for x in d])
    cols=[x[0] for x in d]
    if 'period_end' in cols:
        print(c.execute(f"select count(distinct edinet_code),min(period_end),max(period_end) from {f}").fetchone())
        print(c.execute(f"select year(period_end) y,count(*),count(distinct edinet_code) from {f} group by 1 order by 1").fetchall())
    print(c.execute(f"select * from {f} limit 1").fetchall())
