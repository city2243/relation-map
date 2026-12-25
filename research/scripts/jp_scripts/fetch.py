"""Download queria EDINET parquet files listed in the DuckLake catalog (metadata.db)."""
import duckdb, urllib.request, os, time
S='/tmp/claude-0/s/701532693709/scratchpad'
TABLES=['companies','company_main_customers','affiliated_entities','company_major_shareholders','company_cross_shareholdings','company_segments']
c=duckdb.connect(S+'/jp_meta/metadata.db',read_only=True)
os.makedirs(S+'/jp_raw',exist_ok=True)
for t in TABLES:
    rows=c.execute("""select s.path, t.path, f.path, f.file_size_bytes, f.record_count from ducklake_table t
      join ducklake_schema s using(schema_id) join ducklake_data_file f using(table_id)
      where s.schema_name='filings' and t.table_name=? and t.end_snapshot is null and s.end_snapshot is null and f.end_snapshot is null""",[t]).fetchall()
    assert len(rows)==1
    sp,tp,fp,size,n=rows[0]
    url=f'https://data.queria.io/edinet/tables/{sp}{tp}{fp}'
    req=urllib.request.Request(url,headers={'User-Agent':'research-client'})
    with urllib.request.urlopen(req,timeout=300) as r: data=r.read()
    assert len(data)==size,(t,len(data),size)
    open(f'{S}/jp_raw/{t}.parquet','wb').write(data)
    print(t,n,size,url); time.sleep(1)
