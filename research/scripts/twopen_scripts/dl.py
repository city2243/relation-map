import subprocess,time,json,sys
R="/tmp/claude-0/s/701532693709/scratchpad/twopen/raw/"
T="https://openapi.twse.com.tw/v1"; O="https://www.tpex.org.tw/openapi/v1"
tw=["t187ap02_L","t187ap03_L","t187ap03_P","t187ap04_L","t187ap05_L","t187ap05_P","t187ap08_L","t187ap09_L","t187ap10_L","t187ap11_L","t187ap11_P","t187ap12_L","t187ap13_L","t187ap14_L","t187ap22_L","t187ap23_L","t187ap24_L","t187ap25_L","t187ap26_L","t187ap27_L","t187ap29_A_L","t187ap30_L","t187ap34_L","t187ap38_L","t187ap46_L_6","t187ap46_L_9","t187ap46_L_13","t187ap46_L_18","t187ap46_L_20","t187ap18","t187ap47_L"]
tw=["/opendata/"+x for x in tw]+["/company/newlisting","/company/suspendListingCsvAndHtml","/company/applylistingLocal","/company/applylistingForeign","/opendata/t187ap07_L_ci"]
tp=["/mopsfin_t187ap"+x for x in ["02_O","03_O","03_R","04_O","05_O","08_O","09_O","10_O","11_O","11_R","12_O","13_O","22_O","23_O","24_O","25_O","26_O","27_O","29_A_O","30_O","34_O"]]
tp+=["/t187ap05_R","/mopsfin_t187ap05_OA","/mopsfin_187ap17_O","/mopsfin_t187ap14_O","/t187ap46_O_6","/t187ap46_O_9","/t187ap46_O_13","/t187ap46_O_20","/tpex_gisa_company","/tpex_esb_applicant_companies","/tpex_esb_recommended_dealer","/tpex_esb_capitals_rank","/bond_ISSBD4_data","/bond_ISSBD5_data","/bond_ISSBD6_data","/bond_ISSBD10_data","/tpex_international_bond_issue_org"]
for src,base,ps in [("twse",T,tw),("tpex",O,tp)]:
    for p in ps:
        n=p.split("/")[-1]; f=f"{R}{src}__{n}.json"
        r=subprocess.run(["curl","-sS","-A","research-client","-H","Accept: application/json","--max-time","120","-o",f,"-w","%{http_code}",base+p],capture_output=True,text=True)
        try:
            d=json.load(open(f,encoding="utf-8-sig")); 
            info=f"rows={len(d)} keys={list(d[0].keys()) if d else []}" if isinstance(d,list) else "dict "+str(d)[:200]
            s=json.dumps(d[0],ensure_ascii=False)[:500] if isinstance(d,list) and d else ""
        except Exception as e:
            info="ERR "+str(e)+" "+open(f,"rb").read(150).decode("utf8","replace"); s=""
        print(src,n,r.stdout,r.stderr.strip(),info,"\n   ",s,flush=True)
        time.sleep(1)
