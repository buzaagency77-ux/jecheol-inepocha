# 사용: python3 pub.py card|reel   (1번 @seasonal_table, 12/15) — 캡션·미디어는 이 브랜치 st1215/ 에서 읽음
import os,sys,json,time,urllib.request,urllib.parse
G='https://graph.instagram.com/v21.0'
RAW='https://raw.githubusercontent.com/buzaagency77-ux/jecheol-inepocha/claude/project-thread-ptlqnz/st1215/'
T=os.environ['IG_ACCESS_TOKEN']
def call(path,data=None,method='POST'):
    data=dict(data or {}); data['access_token']=T
    try:
        if method=='GET': r=urllib.request.urlopen(f'{G}/{path}?'+urllib.parse.urlencode(data),timeout=180)
        else: r=urllib.request.urlopen(urllib.request.Request(f'{G}/{path}',urllib.parse.urlencode(data).encode()),timeout=180)
    except urllib.error.HTTPError as e: raise SystemExit(f'HTTP {e.code} {e.read()[:400]}')
    return json.loads(r.read())
def wait(cid):
    for _ in range(120):
        st=call(cid,{'fields':'status_code,status'},'GET')
        if st.get('status_code')=='FINISHED': return
        if st.get('status_code')=='ERROR': raise SystemExit(f'ERROR {st}')
        time.sleep(5)
    raise SystemExit('timeout')
kind=sys.argv[1]
mark=f'/opt/w/posted_{kind}.json'
if os.path.exists(mark): raise SystemExit('이미 게시됨 '+open(mark).read())
me=call('me',{'fields':'id,username'},'GET'); assert me['username']=='seasonal_table',me
cap=urllib.request.urlopen(RAW+f'caption_{kind}.txt').read().decode().strip()
if kind=='card':
    kids=[call(f"{me['id']}/media",{'image_url':RAW+f'{i:02d}.jpg','is_carousel_item':'true'})['id'] for i in range(1,9)]
    for c in kids: wait(c)
    cid=call(f"{me['id']}/media",{'media_type':'CAROUSEL','children':','.join(kids),'caption':cap})['id']
else:
    cid=call(f"{me['id']}/media",{'media_type':'REELS','video_url':RAW+'uj_reel.mp4','cover_url':RAW+'uj_cover.jpg','caption':cap,'share_to_feed':'true'})['id']
wait(cid)
mid=call(f"{me['id']}/media_publish",{'creation_id':cid})['id']
info=call(mid,{'fields':'permalink,timestamp'},'GET')
os.makedirs('/opt/w',exist_ok=True); json.dump({'media_id':mid,'permalink':info.get('permalink'),'posted_at':info.get('timestamp')},open(mark,'w'))
print(kind,info.get('permalink'))
