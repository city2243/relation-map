"""Parquet -> utf-8-sig CSV. Parts are kept under 5.8 MB, each with a header."""
import duckdb, csv, io, glob, os
S='/tmp/claude-0/s/701532693709/scratchpad'
R=S+'/jp_raw'; O=S+'/jp'; LIMIT=5_800_000
c=duckdb.connect()
def write(name, sql):
    cur=c.execute(sql); cols=[d[0] for d in cur.description]; rows=cur.fetchall()
    def enc(r):
        b=io.StringIO(); csv.writer(b).writerow(r); return b.getvalue().encode('utf-8')
    head=b'\xef\xbb\xbf'+enc(cols); parts=[[head]]; size=len(head)
    for r in rows:
        x=enc(r)
        if size+len(x)>LIMIT: parts.append([head]); size=len(head)
        parts[-1].append(x); size+=len(x)
    for i,p in enumerate(parts,1):
        fn=f'{O}/{name}.csv' if len(parts)==1 else f'{O}/{name}_part{i}.csv'
        open(fn,'wb').write(b''.join(p))
        print(os.path.basename(fn),len(p)-1,os.path.getsize(fn))
def src(t): return f"read_parquet('{R}/{t}.parquet')"
write('companies', f"select * from {src('companies')} order by edinet_code")
write('company_main_customers', f"select * from {src('company_main_customers')} order by edinet_code,period_end,line_number")
write('affiliated_entities_latest', f"""select * from {src('affiliated_entities')}
  qualify dense_rank() over (partition by edinet_code order by submit_date desc, document_id desc)=1 order by edinet_code,row_sequence""")
for t,o in [('company_major_shareholders','rank'),('company_cross_shareholdings','holder,holding_type,line_number'),('company_segments','segment_type,segment_member')]:
    write(t+'_latest', f"select * from {src(t)} qualify period_end=max(period_end) over (partition by edinet_code) order by edinet_code,{o}")
