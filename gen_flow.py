import math
F="Pretendard, 'Pretendard Variable', sans-serif"
G='#22775A'; GL='#E8F4EE'; GD='#175C45'; TXT='#222222'; SUB='#767676'; LINE='#ECEDEC'; BORDER='#DADDDB'
ARROW='#6E56CF'
out=[]
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def tw(s,size):
    w=0
    for ch in s:
        o=ord(ch)
        if 0xAC00<=o<=0xD7A3 or 0x3130<=o<=0x318F: w+=0.93*size
        elif ch==' ': w+=0.28*size
        elif ch in 'ilI.,|·:;!\'': w+=0.3*size
        elif ch.isupper() or ch in 'mwMW': w+=0.68*size
        else: w+=0.56*size
    return w
def fit(s,size,maxw):
    if tw(s,size)<=maxw: return s
    while s and tw(s+'…',size)>maxw: s=s[:-1]
    return s+'…'
def R(x,y,w,h,fill='none',stroke=None,rx=0,sw=1,dash=None,op=None,name=None):
    a=f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"'
    if stroke: a+=f' stroke="{stroke}" stroke-width="{sw}"'
    if dash: a+=f' stroke-dasharray="{dash}"'
    if op is not None: a+=f' fill-opacity="{op}"'
    if name: a+=f' id="{esc(name)}"'
    out.append(a+'/>')
def T(x,y,s,size=14,w=400,fill=TXT,anchor='start',name=None):
    nm=f' id="{esc(name)}"' if name else ''
    out.append(f'<text{nm} x="{x:.1f}" y="{y:.1f}" font-family="{F}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{esc(s)}</text>')
def P(d,stroke='none',fill='none',sw=1.5,extra=''):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')
def C(cx,cy,r,fill='none',stroke=None,sw=1):
    a=f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}"'
    if stroke: a+=f' stroke="{stroke}" stroke-width="{sw}"'
    out.append(a+'/>')
def G0(name): out.append(f'<g id="{esc(name)}">')
def G1(): out.append('</g>')
ICONS={
'search':'<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
'bell':'<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
'chat':'<path d="M4 12a8 7 0 1 1 3 5.5L4 20l1-4a7 7 0 0 1-1-4z"/><path d="M8.5 12h.01M12 12h.01M15.5 12h.01"/>',
'menu':'<path d="M4 7h16M4 12h16M4 17h16"/>',
'chev':'<path d="M6 9l6 6 6-6"/>',
'filter':'<path d="M4 5h16l-6 7v6l-4 2v-8z"/>',
'img':'<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 17l-5-5-8 7"/>',
'eye':'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
'cal':'<rect x="3" y="4" width="18" height="17" rx="2"/><path d="M3 9h18M8 2v4M16 2v4"/>',
'check':'<path d="M5 12l5 5L20 7"/>',
'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
'back':'<path d="M15 5l-7 7 7 7"/>',
'x':'<path d="M6 6l12 12M18 6L6 18"/>',
'mega':'<path d="M3 10v4h4l6 4V6L7 10z"/><path d="M17 9a4 4 0 0 1 0 6"/>',
'write':'<path d="M14 4H6a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-6"/><path d="M9 15l1-4 8-8 3 3-8 8z"/>',
'home':'<path d="M4 11l8-7 8 7v9H4z"/>',
'cap':'<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
'doc':'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
'horn':'<path d="M3 10v4h3l8 5V5L6 10z"/>',
'user':'<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/>',
}
def I(name,x,y,s=20,stroke=TXT,sw=2,fill='none'):
    k=s/24
    out.append(f'<g transform="translate({x:.1f},{y:.1f}) scale({k:.4f})" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')
def chip(x,y,label,on=False,h=30,size=13,dash=False,icon=None):
    w=tw(label,size)+24+(18 if icon else 0)
    R(x,y,w,h,'#FFFFFF' if not on else GL,G if on else BORDER,h/2,1,'4 3' if dash else None)
    tx=x+12
    if icon: I(icon,x+10,y+(h-14)/2,14,GD if on else '#555555'); tx+=18
    T(tx,y+h/2+size*0.36,label,size,500 if on else 400,GD if on else '#555555')
    return w

W,H=390,844
def topbar(ox,oy):
    C(ox+24,oy+32,7,'#3E9C78'); C(ox+32,oy+32,7,G)
    T(ox+44,oy+39,'이화이언',19,600)
    for i,n in enumerate(['search','bell','chat','menu']):
        I(n,ox+262+i*32,oy+21,22)
    C(ox+305,oy+22,3.5,'#E5484D')
def header(ox,oy):
    topbar(ox,oy)
    R(ox+16,oy+62,358,42,'#FFFFFF',BORDER,10)
    T(ox+36,oy+88,'이화 계보',14,400,'#333333'); I('chev',ox+344,oy+75,16,'#888888')
    T(ox+16,oy+146,'이화 계보',24,600,'#333333')
    T(ox+16,oy+168,'강의에 대한 족보를 확인해 보세요.',12,400,SUB)
    R(ox+16,oy+182,358,38,'#F6F7F6',None,8)
    I('mega',ox+30,oy+192,18,'#3E9C78'); T(ox+56,oy+206,'이화이언 이화계보 게시판 정책',13,400,'#333333')
    return oy+236
def searchrow(ox,y,text='강의 찾기',filled=False,fcount=0):
    R(ox+16,y,308,44,'#FFFFFF',BORDER,22)
    I('search',ox+32,y+13,18,'#444444')
    T(ox+58,y+27,fit(text,14,230),14,500 if filled else 400,TXT if filled else '#666666')
    if filled: I('x',ox+298,y+15,14,'#888888')
    R(ox+330,y,44,44,'#FFFFFF',G if fcount else BORDER,22)
    I('filter',ox+343,y+13,18,'#333333')
    if fcount:
        C(ox+368,y+4,9,G); T(ox+368,y+8,str(fcount),11,600,'#FFFFFF','middle')
    return y+44
def tabs(ox,y,n=0,active='all'):
    T(ox+16,y+18,'전체',15,600 if active=='all' else 500,TXT if active=='all' else SUB)
    T(ox+64,y+18,f'내 과목 {n}',15,600 if active=='mine' else 500,TXT if active=='mine' else SUB)
    return y+28
def chiprow(ox,y,sort='최신순'):
    x=ox+16; x+=chip(x,y,'공감한 글')+6; chip(x,y,'스크랩한 글')
    sw=tw(sort,13)
    T(ox+374,y+20,sort,13,500,'#333333','end'); I('chev',ox+374-sw-18,y+8,14,'#333333')
    return y+30
def badge(x,y,t,kind='base'):
    fill,col={'base':('#F1F1F1','#444444'),'mid':('#E6F3EC','#1F6F52'),'fin':('#E7F0FB','#1E5FA8')}[kind]
    w=tw(t,12)+12
    R(x,y,w,22,fill,None,3); T(x+6,y+15.5,t,12,500,col); return w
def card(ox,y,b,title,prev,nimg,views,ago):
    x=ox+16
    for t,k in b: x+=badge(x,y+14,t,k)+4
    T(ox+16,y+58,title,16,500,'#333333')
    yy=y+66
    if prev: T(ox+16,yy+16,fit(prev,13,358),13,400,'#555555'); yy+=24
    mx=ox+16; my=yy+10
    if nimg:
        I('img',mx,my,13,'#1F6F52'); T(mx+17,my+11,str(nimg),12,500,'#1F6F52'); mx+=34; T(mx,my+11,'|',12,400,'#BBBBBB'); mx+=12
    I('eye',mx,my,13,SUB); T(mx+17,my+11,str(views),12,400,SUB); mx+=17+tw(str(views),12)+8
    T(mx,my+11,'|',12,400,'#BBBBBB'); T(mx+10,my+11,ago,12,400,SUB)
    end=my+28
    P(f'M{ox} {end} H{ox+W}',LINE,sw=1)
    return end
ALL=[([('2026년도','base'),('2학기','base'),('중간고사','mid')],'전자회로II/김OO','',2,5,'3시간 전'),
     ([('2026년도','base'),('2학기','base'),('퀴즈','mid')],'디지털통신/박OO','세번째 퀴즈 (만점 10점) systematic code인 경우이고, 각각 value',0,11,'3시간 전'),
     ([('2026년도','base'),('2학기','base'),('중간고사','mid')],'주제로살펴보는서양사/김OO','',4,18,'3시간 전')]
RES=[([('2026년도','base'),('1학기','base'),('중간고사','mid')],'통합적사고와글쓰기/김수경','교수님이 올려주신 기출 그대로 캡처했어요',3,42,'5월 2일'),
     ([('2025년도','base'),('2학기','base'),('기말고사','fin')],'통합적사고와글쓰기/김수경','서술형 2문항, 개요 작성 후 본문',0,31,'25.12.20'),
     ([('2025년도','base'),('1학기','base'),('중간고사','mid')],'통합적사고와글쓰기/김수경','',2,58,'25.04.25')]
FA=[([('2026년도','base'),('2학기','base'),('중간고사','mid')],'전자회로II/김OO','',2,5,'3시간 전'),
    ([('2026년도','base'),('2학기','base'),('중간고사','mid')],'주제로살펴보는서양사/김OO','',4,18,'3시간 전'),
    ([('2025년도','base'),('2학기','base'),('중간고사','mid')],'디지털통신/박OO','2번 문제 증명 과정까지 적었어요',0,27,'25.10.24')]
def cards(ox,y,lst,limit):
    for c in lst:
        if y>limit: break
        y=card(ox,y,*c)
    return y
def fab(ox,oy,bottom=84):
    cx,cy=ox+346,oy+H-bottom-28
    C(cx,cy+2,28,'#000000'); out[-1]=out[-1].replace('/>',' fill-opacity="0.12"/>')
    C(cx,cy,28,'#1E9E7A'); I('write',cx-12,cy-12,24,'#FFFFFF')
def tabbar(ox,oy,active=1):
    y=oy+H-68
    R(ox,y,W,68,'#FFFFFF'); P(f'M{ox} {y} H{ox+W}',LINE)
    names=[('home','홈'),('cap','캠퍼스'),('doc','게시판'),('horn','공지사항'),('user','마이페이지')]
    for i,(ic,lab) in enumerate(names):
        cx=ox+39+i*78
        col=G if i==active else '#9A9A9A'
        I(ic,cx-11,y+12,22,col,2,'none')
        T(cx,y+52,lab,11,600 if i==active else 400,col if i==active else SUB,'middle')
def screen_frame(ox,oy,name):
    out.append(f'<g id="{esc(name)}">')
    out.append(f'<clipPath id="clip{len(out)}"><rect x="{ox}" y="{oy}" width="{W}" height="{H}" rx="0"/></clipPath>')
    cid=f'clip{len(out)-1}'
    out.append(f'<g clip-path="url(#{cid})">')
    R(ox,oy,W,H,'#FFFFFF','#D0D3D1',0,1)
def screen_end(): out.append('</g></g>')

HOT={}
def tap(key,x,y,r=20):
    HOT[key]=(x,y)
def tapring(x,y,r=22):
    C(x,y,r,'none',ARROW,2); out[-1]=out[-1].replace('/>',' stroke-dasharray="3 3"/>')

# ---------- screens ----------
def s_base(ox,oy):
    screen_frame(ox,oy,'① 기본 화면')
    y=header(ox,oy); y=searchrow(ox,y); y=tabs(ox,y+14); y=chiprow(ox,y+12)
    cards(ox,y+10,ALL,oy+H-100); fab(ox,oy); tabbar(ox,oy); screen_end()
    tap('base_search',ox+120,oy+258); tap('base_filter',ox+352,oy+258); tap('base_mine',ox+100,oy+296)
def s_filter(ox,oy):
    screen_frame(ox,oy,'② 필터 버튼을 누름')
    y=header(ox,oy); y=searchrow(ox,y); y=tabs(ox,y+14); y=chiprow(ox,y+12); cards(ox,y+10,ALL,oy+H)
    R(ox,oy,W,H,'#000000',None,0,op=0.45)
    sy=oy+322
    P(f'M{ox} {sy+18} Q{ox} {sy} {ox+18} {sy} H{ox+W-18} Q{ox+W} {sy} {ox+W} {sy+18} V{oy+H} H{ox} Z',fill='#FFFFFF')
    R(ox+175,sy+10,40,4,'#D5D8D5',None,2)
    T(ox+20,sy+46,'상세 검색',18,600); I('x',ox+348,sy+30,20,'#333333')
    y=sy+76
    T(ox+20,y,'기간',13,600); T(ox+50,y,'· 수강년도 기준',13,400,'#666666')
    x=ox+20; y+=12
    row=[('전체',False),('최근 1년',False),('최근 3년',True),('최근 5년',False)]
    for t,on in row: x+=chip(x,y,t,on,34)+6
    chip(ox+20,y+40,'직접 선택',False,34,icon='cal')
    y+=96
    T(ox+20,y,'계보 종류',13,600); T(ox+78,y,'· 여러 개 선택',13,400,'#666666')
    x=ox+20; y+=12
    for t,on in [('전체',False),('중간고사',True),('기말고사',False),('퀴즈',False),('그 외',False)]: x+=chip(x,y,t,on,34)+6
    y+=62
    T(ox+20,y,'단어',13,600); y+=12
    R(ox+20,y,350,44,'#F4F5F4',None,10); T(ox+34,y+27,'포함할 단어',13,500,'#444444'); T(ox+118,y+27,'예: 서술형',14,400,'#9A9A9A')
    y+=52
    R(ox+20,y,350,44,'#F4F5F4',None,10); T(ox+34,y+27,'제외할 단어',13,500,'#444444'); T(ox+118,y+27,'이 단어가 들어간 글은 빼요',14,400,'#9A9A9A')
    y+=60
    R(ox+20,y,92,52,'#F4F5F4',None,10); T(ox+66,y+31,'초기화',15,500,'#333333','middle')
    R(ox+120,y,250,52,G,None,10); T(ox+245,y+31,'글 128개 보기',15,600,'#FFFFFF','middle')
    screen_end()
    tap('filter_apply',ox+245,y+26)
def s_applied(ox,oy):
    screen_frame(ox,oy,'③ 필터 적용 후')
    y=header(ox,oy); y=searchrow(ox,y,fcount=2)
    y+=10; T(ox+16,y+19,'글 128개',12,500,'#555555')
    x=ox+72
    for t in ['최근 3년','중간고사']:
        w=tw(t,12)+40; R(x,y,w,28,GL,G,14); T(x+12,y+18,t,12,500,GD); I('x',x+w-22,y+8,12,GD); x+=w+6
    T(ox+374,y+19,'모두 해제',12,500,G,'end')
    y=tabs(ox,y+28+12); y=chiprow(ox,y+12)
    cards(ox,y+10,FA,oy+H-100); fab(ox,oy); tabbar(ox,oy); screen_end()
def searchhead(ox,oy,val=''):
    topbar(ox,oy)
    I('back',ox+14,oy+70,22)
    R(ox+48,oy+60,326,44,'#FFFFFF',G,22,2)
    I('search',ox+64,oy+73,18,'#444444')
    if val:
        T(ox+90,oy+87,val,15,500); P(f'M{ox+90+tw(val,15)+3} {oy+72} V{oy+92}',G,sw=1.5); I('x',ox+350,oy+75,14,'#888888')
    else:
        P(f'M{ox+91} {oy+72} V{oy+92}',G,sw=1.5); T(ox+97,oy+87,'과목명 또는 교수명',15,400,'#9A9A9A')
    P(f'M{ox} {oy+116} H{ox+W}',LINE)
    return oy+116
def s_focus(ox,oy):
    screen_frame(ox,oy,'④ 검색창을 누름')
    y=searchhead(ox,oy)
    T(ox+16,y+34,'최근 검색',13,600); T(ox+374,y+34,'전체 삭제',12,400,'#555555','end')
    y+=48
    for t in ['전자회로II · 김OO','디지털통신 · 박OO']:
        I('clock',ox+16,y+17,16,SUB); T(ox+42,y+30,t,14,400); I('x',ox+356,y+19,13,'#888888')
        P(f'M{ox+16} {y+52} H{ox+374}','#F0F1F0'); y+=52
    T(ox+16,y+34,'과목명이나 교수명을 입력하면',12,400,'#666666')
    T(ox+16,y+54,'과목과 교수님을 함께 골라 검색할 수 있어요.',12,400,'#666666')
    tabbar(ox,oy); screen_end()
    tap('focus_input',ox+200,oy+82)
def s_typing(ox,oy):
    screen_frame(ox,oy,"⑤ '통합' 입력 중")
    y=searchhead(ox,oy,'통합')
    T(ox+16,y+30,'과목 · 교수 선택',12,500,'#555555'); y+=42
    rows=[('통합적사고와글쓰기','김수경 교수','글 24'),('통합적사고와글쓰기','홍성훈 교수','글 12'),('통합적사고와글쓰기','교수 전체','글 61'),('통합과학의이해','이OO 교수','글 3')]
    first=None
    for c1,c2,n in rows:
        T(ox+16,y+24,'통합',14,600,G); T(ox+16+tw('통합',14),y+24,c1[2:],14,400)
        T(ox+16,y+44,c2,12,400,'#666666'); T(ox+374,y+34,n,12,400,'#666666','end')
        if first is None: first=y+30
        P(f'M{ox+16} {y+58} H{ox+374}','#F0F1F0'); y+=58
    T(ox+16,y+30,"교수명이 '통합'인 결과 없음",12,500,'#555555'); y+=42
    I('search',ox+16,y+16,16,SUB); T(ox+42,y+29,"'통합'이 제목·내용에 들어간 글 보기",14,400,'#444444')
    tabbar(ox,oy); screen_end()
    tap('typing_first',ox+120,first)
def s_result(ox,oy,added=False):
    screen_frame(ox,oy,'⑦ 시간표에 추가한 직후' if added else '⑥ 과목·교수 선택 결과')
    y=header(ox,oy); y=searchrow(ox,y,'통합적사고와글쓰기 · 김수경',True)
    y+=12
    T(ox+16,y+21,'글 24개',13,600); T(ox+70,y+21,'· 수강년도순',13,400,'#555555')
    bw=tw('시간표에 있음' if added else '시간표에 추가',13)+44
    bx=ox+374-bw
    if added:
        R(bx,y,bw,34,G,None,17); I('check',bx+12,y+10,14,'#FFFFFF',2.4); T(bx+30,y+22,'시간표에 있음',13,600,'#FFFFFF')
    else:
        R(bx,y,bw,34,'#FFFFFF',G,17); I('cal',bx+12,y+10,14,GD); T(bx+30,y+22,'시간표에 추가',13,600,GD)
    btn=(bx+bw/2,y+17)
    y=tabs(ox,y+34+12,1 if added else 0); y=chiprow(ox,y+12,'수강년도순')
    cards(ox,y+10,RES,oy+H-100)
    if added:
        fab(ox,oy,148)
        ty=oy+H-80-52
        R(ox+16,ty,358,52,'#2B2F2D',None,12)
        T(ox+32,ty+31,'시간표에 추가했어요',13,400,'#FFFFFF')
        T(ox+262,ty+31,'실행취소',13,600,'#8FE0BE','end'); T(ox+358,ty+31,'내 과목 보기',13,500,'#FFFFFF','end')
        P(f'M{ox+358-tw("내 과목 보기",13)} {ty+35} H{ox+358}','#FFFFFF',sw=1)
        tap('added_toast',ox+322,ty+26)
    else:
        fab(ox,oy)
        tap('result_add',*btn)
    tabbar(ox,oy); screen_end()
def mine_header(ox,oy,n,active='mine'):
    y=header(ox,oy); y=searchrow(ox,y); y=tabs(ox,y+14,n,active); return y
def s_mine_empty(ox,oy):
    screen_frame(ox,oy,'⑧ 내 과목 탭 (0개)')
    y=mine_header(ox,oy,0)
    P(f'M{ox+64} {y+8} H{ox+64+tw("내 과목 0",15)}',TXT,sw=2)
    cy=y+90
    I('cal',ox+177,cy-18,36,'#9AA39E',1.8)
    T(ox+195,cy+44,'시간표에 등록한 과목이 여기에 보여요',16,600,TXT,'middle')
    T(ox+195,cy+70,'듣는 과목을 시간표에 넣으면',13,400,'#555555','middle')
    T(ox+195,cy+90,'그 과목 족보만 모아볼 수 있어요.',13,400,'#555555','middle')
    by=cy+118
    R(ox+28,by,334,50,G,None,10); I('cal',ox+132,by+16,18,'#FFFFFF'); T(ox+156,by+31,'시간표로 이동',15,600,'#FFFFFF')
    R(ox+28,by+60,334,50,'#FFFFFF',BORDER,10); I('search',ox+116,by+76,18,'#333333'); T(ox+140,by+91,'과목 검색해서 추가',15,500,'#333333')
    fab(ox,oy); tabbar(ox,oy); screen_end()
    tap('empty_tt',ox+195,by+25); tap('empty_search',ox+195,by+85)
def s_mine_one(ox,oy):
    screen_frame(ox,oy,'⑨ 내 과목 탭 (1개 이상)')
    y=mine_header(ox,oy,1)
    P(f'M{ox+64} {y+8} H{ox+64+tw("내 과목 1",15)}',TXT,sw=2)
    y+=14; x=ox+16
    x+=chip(x,y,'모두',False)+6
    x+=chip(x,y,'통합적사고와글쓰기',True)+6
    addx=x; aw=chip(x,y,'＋ 과목 추가',False,dash=True)
    T(ox+374,y-14+4,'시간표',13,500,G,'end'); I('cal',ox+374-tw('시간표',13)-18,y-14-8,14,G)
    tap('one_add',addx+aw/2,y+15); tap('one_tt',ox+350,y-14)
    y=chiprow(ox,y+30+10,'수강년도순')
    cards(ox,y+10,RES,oy+H-100); fab(ox,oy); tabbar(ox,oy); screen_end()
def s_tt(ox,oy):
    G0('⑩ 기존 시간표 화면')
    R(ox,oy,W,H,'#F7F8F7','#B8BDBA',0,1.5,'8 6')
    I('cal',ox+171,oy+340,48,'#9AA39E',1.6)
    T(ox+195,oy+420,'기존 시간표 화면',18,600,'#444444','middle')
    T(ox+195,oy+448,'캠퍼스 › 시간표',13,400,'#666666','middle')
    T(ox+195,oy+476,'여기에 등록한 과목 = 내 과목',13,500,GD,'middle')
    G1()

# ---------- layout ----------
X0=320; COL=620; ROWS=[260,1620,2980]
def pos(c,r): return X0+c*COL, ROWS[r]
layout={'base':(0,0),'filter':(1,0),'applied':(2,0),'focus':(0,1),'typing':(1,1),'result':(2,1),'added':(3,1),'empty':(0,2),'tt':(1,2),'one':(2,2)}
fn={'base':s_base,'filter':s_filter,'applied':s_applied,'focus':s_focus,'typing':s_typing,'result':s_result,'added':lambda a,b:s_result(a,b,True),'empty':s_mine_empty,'tt':s_tt,'one':s_mine_one}
body_start=len(out)
for k,(c,r) in layout.items():
    ox,oy=pos(c,r); fn[k](ox,oy)
    T(ox,oy-18,{'base':'① 기본 화면','filter':'② 필터 버튼을 누름','applied':'③ 필터 적용 후','focus':'④ 검색창을 누름','typing':"⑤ '통합' 입력 중",'result':'⑥ 과목·교수 선택 결과','added':'⑦ 시간표에 추가한 직후','empty':'⑧ 내 과목 탭 (0개)','tt':'⑩ 시간표 (기존 화면)','one':'⑨ 내 과목 탭 (1개 이상)'}[k],16,600,'#333333')
# row titles
for i,t in enumerate(['필터 흐름','검색 → 시간표에 추가 흐름','내 과목 탭']):
    T(X0,ROWS[i]-70,t,32,600,'#111111')

# ---------- notes ----------
NOTES={'base':['연도·학기·종류 배지','제목: 과목/교수','사진 개수 표시','익명벗 삭제','전체 / 내 과목 탭','공감한 글 · 스크랩한 글 칩'],
'filter':['기간 빠른 선택 (수강년도 기준)','기간 기본값: 최근 5년','계보 종류 선택','포함할 단어','제외할 단어 (이름 변경)','결과 수 미리보기 버튼'],
'applied':['적용 조건 칩','조건별 해제','모두 해제','결과 수 표시','필터 버튼 숫자 표시'],
'focus':['검색 전용 화면','최근 검색','검색 안내 문구'],
'typing':['과목·교수 자동완성','교수별 구분','교수 전체 선택','제목·내용 검색'],
'result':['선택한 과목·교수 유지','결과 수 표시','수강년도순 정렬','시간표에 추가 버튼'],
'added':['시간표 추가 완료 표시','실행취소 알림','내 과목 개수 갱신'],
'empty':['내 과목 빈 화면 안내','시간표로 이동','과목 검색해서 추가'],
'tt':['시간표 등록 과목 = 내 과목 (연동)'],
'one':['내 과목 칩','과목 추가 칩','시간표 바로가기','수강년도순 정렬']}
for k,items in NOTES.items():
    c,r=layout[k]; ox,oy=pos(c,r)
    ny=oy+H+28; nh=44+len(items)*24
    out.append(f'<g id="{esc("변경 사항 — "+k)}">')
    R(ox,ny+3,W,nh,'#000000',None,4,op=0.08)
    R(ox,ny,W,nh,'#FFF4B8','#F0DE85',4)
    T(ox+18,ny+28,'바뀐 것',14,600,'#5A4A00')
    for i,t in enumerate(items):
        C(ox+24,ny+50+i*24,2.5,'#5A4A00'); T(ox+34,ny+55+i*24,t,13,400,'#3D3300')
    out.append('</g>')

# ---------- arrows ----------
arrows=[]
def arrow(pts,label,lx,ly,anchor='start'):
    x0,y0=pts[0]
    d=f'M{x0:.1f} {y0:.1f}'
    # rounded polyline
    for i in range(1,len(pts)):
        x,y=pts[i]
        if i<len(pts)-1:
            px,py=pts[i-1]; nx,ny=pts[i+1]
            r=14
            dx1,dy1=(x-px),(y-py); l1=math.hypot(dx1,dy1) or 1
            dx2,dy2=(nx-x),(ny-y); l2=math.hypot(dx2,dy2) or 1
            r=min(r,l1/2,l2/2)
            ax,ay=x-dx1/l1*r,y-dy1/l1*r; bx,by=x+dx2/l2*r,y+dy2/l2*r
            d+=f' L{ax:.1f} {ay:.1f} Q{x:.1f} {y:.1f} {bx:.1f} {by:.1f}'
        else: d+=f' L{x:.1f} {y:.1f}'
    arrows.append((d,label,lx,ly,anchor,pts[0]))
def L(k): c,r=layout[k]; return pos(c,r)
bx,by=L('base'); fx,fy=L('filter'); axx,ay=L('applied'); fox,foy=L('focus'); tx,ty=L('typing'); rx,ry=L('result'); adx,ady=L('added'); ex,ey=L('empty'); ttx,tty=L('tt'); ox1,oy1=L('one')
hx,hy=HOT['base_filter']; arrow([(hx+22,hy),(fx-20,hy),(fx-2,hy)],'필터 버튼',hx+34,hy-10)
hx,hy=HOT['filter_apply']; arrow([(fx+W,hy),(axx-2,hy)],'글 128개 보기',fx+W+16,hy-10)
hx,hy=HOT['base_search']; arrow([(bx,hy),(X0-120,hy),(X0-120,foy+82),(fox-2,foy+82)],'강의 찾기',X0-112,hy-10)
hx,hy=HOT['base_mine']; arrow([(bx,hy+14),(X0-60,hy+14),(X0-60,ey+300),(ex-2,ey+300)],'내 과목 0',X0-52,hy+4)
hx,hy=HOT['focus_input']; arrow([(fox+W,hy),(tx-2,hy)],'입력',fox+W+16,hy-10)
hx,hy=HOT['typing_first']; arrow([(tx+W,hy),(rx-2,hy)],'과목·교수 선택',tx+W+16,hy-10)
hx,hy=HOT['result_add']; arrow([(rx+W,hy),(adx-2,hy)],'시간표에 추가',rx+W+16,hy-10)
hx,hy=HOT['added_toast']; RX=adx+W+80
arrow([(adx+W,hy),(RX,hy),(RX,oy1+300),(ox1+W+2,oy1+300)],'내 과목 보기',adx+W+12,hy-10)
hx,hy=HOT['empty_tt']; arrow([(ex+W,hy),(ttx-2,hy)],'시간표로 이동',ex+W+16,hy-10)
hx,hy=HOT['empty_search']; arrow([(ex,hy),(X0-180,hy),(X0-180,foy+160),(fox-2,foy+160)],'과목 검색해서 추가',X0-172,hy+22)
arrow([(ttx+W,tty+420),(ox1-2,tty+420)],'등록한 과목이 표시됨',ttx+W+16,tty+410)
hx,hy=HOT['one_add']; LANEY=ROWS[2]-130
arrow([(hx,oy1),(hx,LANEY),(X0-240,LANEY),(X0-240,foy+240),(fox-2,foy+240)],'＋ 과목 추가',hx+8,LANEY-8)
hx,hy=HOT['one_tt']; arrow([(hx,oy1+H),(hx,oy1+H+330),(ttx+W/2,oy1+H+330),(ttx+W/2,tty+H+2)],'시간표',hx+8,oy1+H+320) if False else None

out.append('<g id="화면 이동 화살표">')
for d,label,lx,ly,anchor,start in arrows:
    out.append(f'<path d="{d}" fill="none" stroke="{ARROW}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#ah)"/>')
    C(start[0],start[1],5,ARROW)
    w=tw(label,13)+16
    x=lx-8 if anchor=='start' else lx-w+8
    R(x,ly-15,w,22,'#FFFFFF',ARROW,11,1.2)
    T(x+8,ly+1,label,13,500,ARROW)
out.append('</g>')
# tap rings
out.append('<g id="누르는 곳 표시">')
for k,(x,y) in HOT.items():
    if k=='one_tt': continue
    tapring(x,y)
out.append('</g>')

WIDTH=X0+4*COL+120; HEIGHT=ROWS[2]+H+260
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">',
'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="'+ARROW+'"/></marker></defs>',
f'<rect id="배경" width="{WIDTH}" height="{HEIGHT}" fill="#F3F4F3"/>',
f'<text x="{X0}" y="60" font-family="{F}" font-size="40" font-weight="600" fill="#111111">이화계보 목록 개선안 — 화면 흐름</text>',
f'<text x="{X0}" y="92" font-family="{F}" font-size="16" font-weight="400" fill="#555555">보라색 화살표 = 누르면 이동하는 화면 · 점선 원 = 누르는 곳 · 노란 메모 = 바뀐 기능</text>']
svg+=out+['</svg>']
open('/home/claude/figma/이화계보_화면흐름.svg','w',encoding='utf-8').write('\n'.join(svg))
print(WIDTH,HEIGHT,len(out))
