"""수강편람 엑셀(.xlsx) → lectures.js (시간표 '강의 검색' 데이터)

사용: python3 -I gen_lectures.py <수강편람.xlsx>
- 표준 라이브러리만 사용 (openpyxl 없이 xlsx XML 직접 읽기)
- 교수명은 공개 페이지라서 '김OO' 형태로 가림
- 교시 → 시각: 이화여대 교시표 (1교시 08:00, 75분 수업 + 15분 쉬는 시간)
"""
import sys, re, json, zipfile, xml.etree.ElementTree as ET

M = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
DAYS = '월화수목금토일'
PERIOD_START = {1: 8.0, 2: 9.5, 3: 11.0, 4: 12.5, 5: 14.0, 6: 15.5, 7: 17.0, 8: 18.5, 9: 20.0, 10: 21.5}
DUR = 1.25

def col_idx(ref):
    n = 0
    for ch in re.match(r'[A-Z]+', ref).group():
        n = n * 26 + ord(ch) - 64
    return n - 1

def read_rows(path):
    z = zipfile.ZipFile(path)
    shared = []
    if 'xl/sharedStrings.xml' in z.namelist():
        for si in ET.fromstring(z.read('xl/sharedStrings.xml')).iter(M + 'si'):
            shared.append(''.join(t.text or '' for t in si.iter(M + 't')))
    root = ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
    rows = []
    for row in root.iter(M + 'row'):
        vals = {}
        for c in row:
            typ = c.get('t')
            if typ == 'inlineStr':
                v = ''.join(t.text or '' for t in c.iter(M + 't'))
            else:
                v = (c.find(M + 'v').text if c.find(M + 'v') is not None else '') or ''
                if typ == 's':
                    v = shared[int(v)]
            vals[col_idx(c.get('r'))] = v
        rows.append([vals.get(i, '') for i in range(max(vals) + 1)] if vals else [])
    return rows

SEG = re.compile(r'([월화수목금토일])\s*(\d+)(?:~(\d+)|\(\s*[\d:]+~\s*[\d:]+\))\s*([^\s/]+)?')

def parse_time(s):
    slots, rooms = [], []
    for d, p1, p2, room in SEG.findall(s):
        a, b = int(p1), int(p2 or p1)
        start = PERIOD_START[a]
        slots.append([DAYS.index(d), start, PERIOD_START[b] + DUR - start, a, b])
        if room and room not in rooms:
            rooms.append(room)
    return slots, rooms

def mask(name):
    name = name.strip()
    return name[0] + 'OO' if name else '미정'

def main(path):
    rows = read_rows(path)
    head = [h.replace('\n', '') for h in rows[0]]
    ix = {h: i for i, h in enumerate(head)}
    out = []
    for r in rows[1:]:
        if not r or not r[ix['학수번호']]:
            continue
        g = lambda k: (r[ix[k]] if ix[k] < len(r) else '').strip()
        slots, rooms = parse_time(g('요일/교시/교실'))
        out.append({
            'code': g('학수번호'), 'sec': g('분반'), 'n': g('교과목명'), 'kind': g('교과목구분'),
            'area': g('교과영역'), 'col': g('개설학과/전공'), 'gr': g('학년'), 'p': mask(g('교수명')),
            'cr': float(g('학점') or 0), 'slots': [s[:3] for s in slots], 'per': [[s[0], s[3], s[4]] for s in slots],
            'place': ', '.join(rooms) or '-', 'cap': g('정원'), 'type': g('수업유형'),
            'eng': g('영어강의') == 'Y', 'note': g('비고'),
        })
    with open('lectures.js', 'w', encoding='utf-8') as f:
        f.write('/* 2026-2 수강편람에서 변환 (gen_lectures.py). 교수명은 가림 처리 */\n')
        f.write('const LEC_DATA=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(len(out), 'lectures')

if __name__ == '__main__':
    main(sys.argv[1])
