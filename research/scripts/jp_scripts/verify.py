import pandas as pd, glob, os
S='/tmp/claude-0/s/701532693709/scratchpad/jp/'
pd.set_option('display.width',250)
for n in ['companies','company_main_customers','affiliated_entities_latest','company_major_shareholders_latest','company_cross_shareholdings_latest','company_segments_latest']:
    fs=sorted(glob.glob(S+n+'.csv')+glob.glob(S+n+'_part*.csv'))
    d=pd.concat([pd.read_csv(f,encoding='utf-8-sig',dtype=str) for f in fs])
    print('==',n,len(d),d.edinet_code.nunique(),(d.period_end.min(),d.period_end.max()) if 'period_end' in d else '', d.period_end.isna().sum() if 'period_end' in d else '')
    print(list(d.columns))
    if 'securities_code' in d:
        for code in ['80350','40630']: print('  ',code,(d.securities_code==code).sum())
    if n in ('company_main_customers','affiliated_entities_latest'):
        cols=['securities_code','filer_name','period_end']+(['customer_name','revenue','segment_name'] if 'customer_name' in d else ['category_group','name','voting_rights_ratio'])
        print(d[cols].sample(5,random_state=1).to_string(index=False))
        print(d[d.securities_code.isin(['80350','40630'])].groupby('securities_code').tail(3)[cols].to_string(index=False))
        if 'customer_name' in d: print(d[d.customer_name.str.contains('東京エレクトロン|信越',na=False)].tail(4)[cols].to_string(index=False))
        if 'submit_date' in d: print('submit',d.submit_date.min(),d.submit_date.max()); 
    if n=='companies': print(d.listing_status.value_counts(dropna=False).to_dict())
