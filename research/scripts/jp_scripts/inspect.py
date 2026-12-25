import duckdb
c=duckdb.connect('/tmp/claude-0/s/701532693709/scratchpad/jp_meta/metadata.db',read_only=True)
q=lambda s:c.execute(s).fetchall()
print(q("select table_catalog,table_schema,table_name from information_schema.tables"))
print(q("select * from ducklake_metadata"))
print(q("select * from ducklake_snapshot order by snapshot_id desc limit 2"))
for r in q("select s.schema_name,s.path,t.table_id,t.table_name,t.path,t.path_is_relative from ducklake_table t join ducklake_schema s using(schema_id) where t.end_snapshot is null and s.schema_name='filings' and s.end_snapshot is null"):
    tid=r[2]
    f=q(f"select count(*),sum(file_size_bytes),sum(record_count),any_value(path),any_value(path_is_relative) from ducklake_data_file where table_id={tid} and end_snapshot is null")
    d=q(f"select count(*) from ducklake_delete_file where table_id={tid} and end_snapshot is null")
    print(r[3],r[1],r[4],r[5],f,d)
