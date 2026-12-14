# 프로젝트 저장공간이 꽉 차서(12/15) 3번 콘텐츠를 로컬 디스크 /opt/w/3/data 에 두고 guard/publish 실행. 나머지 검사는 그대로.
import sys; sys.path.insert(0,'/mnt/project-files/instagram-drafts/local-news-engine')
import guard, publish
R=guard.load_region('40years2026'); R['data_dir']='/opt/w/3/data'
cmd,d=sys.argv[1],sys.argv[2]
if cmd=='guard':
    cap=open(d+'/caption.txt').read()
    print(guard.check(R,d,cap)); print('통과')
else:
    publish.publish(R,d)
