import os,sys
if not os.environ.get("FINLAB_API_TOKEN","").strip(): sys.exit("FINLAB_API_TOKEN is not set")
import finlab
from finlab import data
finlab.login(os.environ["FINLAB_API_TOKEN"].strip())
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"finlab"); os.makedirs(out,exist_ok=True)
for name in ["company_basic_info","security_categories","security_industry_themes"]:
    try:
        df=data.get(name); df.to_csv(os.path.join(out,name+".csv"),index=False)
        print(name,"ok",df.shape,list(df.columns)[:12],flush=True)
    except Exception as e: print(name,"ERR",repr(e)[:300],flush=True)
print("done")
