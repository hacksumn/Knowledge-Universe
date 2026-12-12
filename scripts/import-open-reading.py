"""Fetch attributed CC BY-SA Wikipedia reading; never fabricate a failed source.
Run from the project root. Existing revision snapshots are reused unless --refresh is set.
"""
import concurrent.futures, datetime, hashlib, json, pathlib, re, sys, time, urllib.parse, urllib.request, urllib.error
root=pathlib.Path(__file__).resolve().parents[1]
plans=(root/'apps/web/src/expansion-plans.ts').read_text()
titles=list(dict.fromkeys(re.findall(r"L\('([^']+)'",plans)))
out=root/'apps/web/src/open-reading.json'
existing=json.loads(out.read_text()) if out.exists() else {}
cache=root/'work/wiki-cache';cache.mkdir(parents=True,exist_ok=True)
def get(title):
 if title in existing and '--refresh' not in sys.argv:return title,existing[title]
 params={'action':'query','format':'json','prop':'extracts|info|revisions|pageprops','titles':title,'explaintext':'1','exsectionformat':'plain','rvprop':'ids|timestamp','inprop':'url','redirects':'1'}
 url='https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode(params)
 for attempt in range(3):
  try:
   req=urllib.request.Request(url,headers={'User-Agent':'KnowledgeUniverse/0.3 (educational reader; https://github.com/hacksumn/Knowledge-Universe)'})
   with urllib.request.urlopen(req,timeout=30) as response:data=json.load(response)
   if 'error' in data:raise ValueError(str(data['error']))
   page=next(iter(data['query']['pages'].values()))
   if 'missing' in page or 'disambiguation' in page.get('pageprops',{}):raise ValueError('Missing or disambiguation page: '+title)
   text=page.get('extract','')
   paras=[p.strip() for p in re.split(r'\n\s*\n',text) if len(p.strip())>160 and len(p.split())>25]
   selected=[];words=0
   for p in paras:
    if words>=900:break
    if len(p.split())>500:
     sentences=re.split(r'(?<=[.!?])\s+',p);p=' '.join(sentences[:12])
    selected.append(p);words+=len(p.split())
   if words<180 or len(selected)<2:raise ValueError(f'Insufficient substantive reading: {title}, {words} words')
   revision=page['revisions'][0]['revid']
   result={'title':page['title'],'url':page['fullurl'],'revision':revision,'revisionUrl':'https://en.wikipedia.org/w/index.php?oldid='+str(revision),'historyUrl':page['fullurl']+'?action=history','contributors':'Wikipedia contributors','license':'CC BY-SA 4.0','licenseUrl':'https://creativecommons.org/licenses/by-sa/4.0/','retrievedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paragraphs':selected,'modifications':'Selected introductory passages; section headings and markup omitted. No images are reproduced.'}
   (cache/(hashlib.sha256(title.encode()).hexdigest()+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2))
   return title,result
  except urllib.error.HTTPError as e:
   if e.code in (429,503) and attempt<2:time.sleep(min(int(e.headers.get('Retry-After','3')),30));continue
   raise
 raise ValueError('Import exhausted retries: '+title)
results=dict(existing);errors=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
 pending={executor.submit(get,title):title for title in titles}
 for future in concurrent.futures.as_completed(pending):
  try:
   title,data=future.result();results[title]=data
  except Exception as e:errors.append({'title':pending[future],'error':str(e)})
out.write_text(json.dumps({t:results[t] for t in titles if t in results},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'requested':len(titles),'imported':len([t for t in titles if t in results]),'words':sum(len(' '.join(results[t]['paragraphs']).split()) for t in titles if t in results),'errors':errors},indent=2))
if errors:sys.exit(1)
