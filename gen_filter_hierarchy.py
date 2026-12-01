F='font-family="Pretendard, sans-serif"'
G='#2F8A65'; GL='#E6F3EC'; INK='#1E2420'; SUB='#6B7370'; MUTE='#9AA19E'; BAND='#F4F5F6'; LINE='#E6E8E7'
o=[]; a=o.append
W=375
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*2+40}" height="250" viewBox="0 0 {W*2+40} 250">')
a(f'<rect width="{W*2+40}" height="250" fill="#FFFFFF"/>')
def frame(x0,title):
    a(f'<text x="{x0}" y="18" font-size="12" font-weight="600" fill="{SUB}" {F}>{title}</text>')
    a(f'<g transform="translate({x0},30)">')
    a(f'<rect width="{W}" height="200" fill="#FFFFFF" stroke="{LINE}"/>')
frame(0,'A안 — 탭 / 띠 위 소프트 칩 / 작은 텍스트 토글')
# L1 tabs
a(f'<text x="20" y="34" font-size="18" font-weight="500" fill="{MUTE}" {F}>전체</text>')
a(f'<text x="76" y="34" font-size="18" font-weight="600" fill="{INK}" {F}>내 과목 <tspan fill="{G}">1</tspan></text>')
a(f'<rect x="72" y="47" width="78" height="2.5" rx="1" fill="{INK}"/>')
a(f'<line x1="0" y1="49.5" x2="{W}" y2="49.5" stroke="{LINE}"/>')
# calendar icon + 시간표
a(f'<g transform="translate(300,20)" stroke="{SUB}" stroke-width="1.5" fill="none"><rect x="0" y="2" width="14" height="13" rx="2"/><line x1="0" y1="6.5" x2="14" y2="6.5"/><line x1="4" y1="0" x2="4" y2="4"/><line x1="10" y1="0" x2="10" y2="4"/></g>')
a(f'<text x="319" y="33" font-size="14" font-weight="500" fill="{SUB}" {F}>시간표</text>')
# L2 band
a(f'<rect x="0" y="50" width="{W}" height="52" fill="{BAND}"/>')
a(f'<text x="36" y="82" font-size="14" font-weight="500" fill="{SUB}" text-anchor="middle" {F}>모두</text>')
a(f'<rect x="66" y="62" width="142" height="30" rx="15" fill="{GL}"/>')
a(f'<text x="137" y="82" font-size="14" font-weight="600" fill="{G}" text-anchor="middle" {F}>통합적사고와글쓰기</text>')
a(f'<text x="222" y="82" font-size="14" font-weight="500" fill="{SUB}" {F}>+ 과목 추가</text>')
# L3 small toggles
y=135
a(f'<g transform="translate(20,{y-11})" fill="none" stroke="{MUTE}" stroke-width="1.4"><path d="M7 12 C2 8 0 6 0 3.6 C0 1.6 1.6 0 3.5 0 C5 0 6.2 1 7 2.2 C7.8 1 9 0 10.5 0 C12.4 0 14 1.6 14 3.6 C14 6 12 8 7 12 Z"/></g>')
a(f'<text x="39" y="{y}" font-size="13" font-weight="400" fill="{SUB}" {F}>공감한 글</text>')
a(f'<line x1="104" y1="{y-10}" x2="104" y2="{y+1}" stroke="{LINE}"/>')
a(f'<g transform="translate(115,{y-12})" fill="none" stroke="{MUTE}" stroke-width="1.4"><path d="M1 1 H11 V13 L6 9.5 L1 13 Z"/></g>')
a(f'<text x="132" y="{y}" font-size="13" font-weight="400" fill="{SUB}" {F}>스크랩한 글</text>')
a(f'<text x="341" y="{y}" font-size="13" font-weight="400" fill="{SUB}" text-anchor="end" {F}>수강년도순</text>')
a(f'<path d="M346 {y-7} l4 4 l4 -4" fill="none" stroke="{SUB}" stroke-width="1.4"/>')
a(f'<line x1="0" y1="152" x2="{W}" y2="152" stroke="{LINE}"/>')
a(f'<text x="20" y="180" font-size="12" fill="{MUTE}" {F}>목록 시작…</text>')
a('</g>')
# B variant: L3 toggled state
x0=W+40
frame(x0,'A안 — 공감한 글 켰을 때')
a(f'<text x="20" y="34" font-size="18" font-weight="500" fill="{MUTE}" {F}>전체</text>')
a(f'<text x="76" y="34" font-size="18" font-weight="600" fill="{INK}" {F}>내 과목 <tspan fill="{G}">1</tspan></text>')
a(f'<rect x="72" y="47" width="78" height="2.5" rx="1" fill="{INK}"/>')
a(f'<line x1="0" y1="49.5" x2="{W}" y2="49.5" stroke="{LINE}"/>')
a(f'<g transform="translate(300,20)" stroke="{SUB}" stroke-width="1.5" fill="none"><rect x="0" y="2" width="14" height="13" rx="2"/><line x1="0" y1="6.5" x2="14" y2="6.5"/><line x1="4" y1="0" x2="4" y2="4"/><line x1="10" y1="0" x2="10" y2="4"/></g>')
a(f'<text x="319" y="33" font-size="14" font-weight="500" fill="{SUB}" {F}>시간표</text>')
a(f'<rect x="0" y="50" width="{W}" height="52" fill="{BAND}"/>')
a(f'<text x="36" y="82" font-size="14" font-weight="500" fill="{SUB}" text-anchor="middle" {F}>모두</text>')
a(f'<rect x="66" y="62" width="142" height="30" rx="15" fill="{GL}"/>')
a(f'<text x="137" y="82" font-size="14" font-weight="600" fill="{G}" text-anchor="middle" {F}>통합적사고와글쓰기</text>')
a(f'<text x="222" y="82" font-size="14" font-weight="500" fill="{SUB}" {F}>+ 과목 추가</text>')
a(f'<g transform="translate(20,{y-11})" fill="{G}" stroke="{G}" stroke-width="1.4"><path d="M7 12 C2 8 0 6 0 3.6 C0 1.6 1.6 0 3.5 0 C5 0 6.2 1 7 2.2 C7.8 1 9 0 10.5 0 C12.4 0 14 1.6 14 3.6 C14 6 12 8 7 12 Z"/></g>')
a(f'<text x="39" y="{y}" font-size="13" font-weight="600" fill="{G}" {F}>공감한 글</text>')
a(f'<line x1="104" y1="{y-10}" x2="104" y2="{y+1}" stroke="{LINE}"/>')
a(f'<g transform="translate(115,{y-12})" fill="none" stroke="{MUTE}" stroke-width="1.4"><path d="M1 1 H11 V13 L6 9.5 L1 13 Z"/></g>')
a(f'<text x="132" y="{y}" font-size="13" font-weight="400" fill="{SUB}" {F}>스크랩한 글</text>')
a(f'<text x="341" y="{y}" font-size="13" font-weight="400" fill="{SUB}" text-anchor="end" {F}>수강년도순</text>')
a(f'<path d="M346 {y-7} l4 4 l4 -4" fill="none" stroke="{SUB}" stroke-width="1.4"/>')
a(f'<line x1="0" y1="152" x2="{W}" y2="152" stroke="{LINE}"/>')
a(f'<text x="20" y="180" font-size="12" fill="{MUTE}" {F}>공감한 글만 표시 중…</text>')
a('</g></svg>')
open('이화계보_필터위계.svg','w').write('\n'.join(o))
