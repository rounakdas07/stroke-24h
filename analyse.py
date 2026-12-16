import json,sys,collections,re,math,os,hashlib,time,subprocess,io,csv,zipfile,random,urllib.parse
from pathlib import Path
def get(url):
    cache=Path('.cache');cache.mkdir(exist_ok=True)
    f=cache/hashlib.sha256(url.encode()).hexdigest()
    if not f.exists():
        data=subprocess.check_output(['curl','--fail','-LsS','--max-time','120','--retry','3',url])
        if len(data)<10: raise ValueError('Empty response at '+url)
        f.write_bytes(data)
    return f.read_bytes()
def summarise(input_label,pulled,reasons,rows,cols,source,method,scope,sort,actions,headline,summary,extra=''):
    assert len(rows)>=10 and len(actions)==3 and len(rows)==len(set(r[0] for r in rows))
    assert all(len(r)==len(cols) and all(str(v).strip() for v in r) for r in rows)
    assert pulled==sum(reasons.values())+len(rows),(pulled,dict(reasons),len(rows))
    dest=Path('.')
    with open('data.csv','w',encoding='utf-8',newline='') as f:
        writer=csv.writer(f);writer.writerow(cols);writer.writerows(rows)
    sample=random.Random(161226).sample(list(enumerate(rows,1)),10)
    report=[input_label+' pulled: '+str(pulled),'Ranked rows kept: '+str(len(rows)),'Removed or consolidated (first applicable reason):']+['  '+k+': '+str(v) for k,v in reasons.items()]
    report+=['',extra,'Ranking: '+sort,'Method: '+method,'Limits: '+scope,'','10 random ranked rows, without replacement. Python seed 161226.','Rank | '+' | '.join(cols)]
    report.extend(' | '.join(map(str,[i]+list(r))) for i,r in sample)
    report+=['','Sources']+[a+' '+b for a,b in source]
    Path('quality-report.txt').write_text('\n'.join(report)+'\n')
    print('\n'.join(report[:3]),headline,summary,sep='\n')
    Path('analysis.json').write_text(json.dumps(dict(label=input_label,pulled=pulled,reasons=reasons,cols=cols,source=source,method=method,scope=scope,sort=sort,actions=actions,headline=headline,summary=summary,extra=extra,sample=sample),ensure_ascii=False))
import openpyxl as xl
u='https://new.strokeaudit.org/SSNAP0_Parent/file/51/JanMar2026-FullResultsPortfolio.xlsx'
b=xl.load_workbook(io.BytesIO(get(u)),read_only=True,data_only=True)
s=list(b['H. Team centred 72h'].iter_rows(max_row=312,values_only=True))
c=collections.Counter();out=[];n=0
assert s[282][1]=='H10.25' and s[309][1]=='H11.25'
for col in range(5,len(s[3])):
    name=s[3][col]
    if not name:continue
    n+=1
    vals=[s[v-1][col] for v in [283,284,310,311]]
    if not all(isinstance(v,(float,int)) for v in vals):c['Suppressed or missing counts']+=1;continue
    ot,a,pt,b=vals
    if min(a,b)<50:c['Fewer than 50 applicable in either discipline']+=1;continue
    assert ot<=a and pt<=b
    assert abs(ot*100/a-s[284][col])<0.06 and abs(pt*100/b-s[311][col])<0.06
    if ot/a<0.5 or pt/b<0.5:c['Less than half assessed within 24 hours in one or both disciplines']+=1;continue
    out.append([xl.utils.get_column_letter(col+1),name,min(ot,pt),ot,a,round(ot*100/a,1),pt,b,round(pt*100/b,1)])
out.sort(key=lambda r:(-r[2],r[1]))
summarise('Named admitting team columns',n,c,out,['Sheet column','Stroke team','Lower count','OT within 24h','OT applicable','OT %','Physio within 24h','Physio applicable','Physio %'],[('SSNAP · January to March 2026',u),('Official file listing','https://ckan.publishing.service.gov.uk/dataset/sentinel-stroke-national-audit-programme-clinical-results-25-26/resource/35029855-ba52-429c-bdaa-be678156d333')],'The Sentinel Stroke National Audit Programme reports teams that routinely admit patients on the H. Team centred 72h sheet. Compare occupational therapy (OT, H10.25–27) and physiotherapy (H11.25–27) assessments within 24 hours of the audit clock starting. Require at least 50 applicable patients and half assessed in each discipline. These thresholds select larger, active early assessment services.','Separate discipline totals can include the same people. The lower count is not the number seen by both teams. The data do not identify bed-bound patients, trial eligibility, available staff time or willingness to run a study.','Use the lower of the two assessment counts so a large volume in one discipline cannot dominate. Break ties by team name.',[f'{r[1]} — {r[3]} early OT and {r[6]} early physiotherapy assessments. {q}' for r,q in zip(out,['Ask how many early assessments happen at the bedside.','Check when both therapy teams could join an introductory visit.','Ask which ward staff could document reasons for missed sessions.'])],f'{len(out)} stroke teams assessed at least half of eligible patients early in each discipline',f'In January to March 2026, {len(out)} of {n} admitting teams met both the volume and timing screens. {out[0][1]} recorded {out[0][3]} occupational therapy assessments and {out[0][6]} physiotherapy assessments within 24 hours. Start with the teams that saw substantial numbers in both disciplines to ask about bedside rehabilitation.')
