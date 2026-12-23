import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from figlib import *
from figlib import INK, MUTED, CARD, LINE
import figlib as L
OUT = pathlib.Path(__file__).parent
FIGS = {}
A, AS, S, SS = L.ACCENT, L.ACCENT_SOFT, L.SECOND, L.SECOND_SOFT
def fig(i, t):
    def d(fn): FIGS[i] = (t, fn); return fn
    return d
def H(f, s): f.text(f.w/2, 38, s, 21, INK, 700)
def band(f, x, y, w, h, c, stroke=None):
    f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c}"' + (f' stroke="{stroke}" stroke-width="2"' if stroke else '') + '/>')

@fig('1-1', '2026년 4월에 겹친 네 가지 일')
def a():
    f = Fig(1000, 560); H(f, '2026년 4월에 겹친 네 가지 일')
    X = lambda d: 190 + (d+1)*25.0      # 3월 31일 = 0
    for d in (1, 8, 15, 22, 29):
        f.line(X(d), 92, X(d), 520, LINE, 1.5, dash=True); f.text(X(d), 76, f'4월 {d}일', 14.5, MUTED)
    rows = [('바뀜', 150, A, [(4, '구독 조건 변경', 0), (16, '지시문에 길이 제한', 0), (23, '품질 저하 경위 공개', 1)]),
            ('뚫림', 255, S, [(0, 'axios 악성 버전(3/31)', 0), (19, 'Vercel 침해 공지', 0), (22, 'Bitwarden CLI', 1)]),
            ('막힘', 360, A, [(8, '드라이버 계정 정지 보도', 0), (20, 'Copilot 새 가입 중단', 0), (23, 'GitHub 병합 사고', 1), (29, 'Copy Fail', 0)]),
            ('떠남', 465, S, [(14, 'Cal.com 비공개 전환', 0), (28, 'Ghostty 이전 발표', 0)])]
    for l, y, c, ev in rows:
        band(f, 40, y-24, 100, 48, AS if c == A else SS); f.text(90, y, l, 18, INK, 700)
        f.line(160, y, 965, y, c, 2.5)
        for d, t, below in ev:
            x = X(d); f.dot(x, y, 7, c == A)
            anc = 'end' if d >= 27 else ('start' if d == 0 else 'middle')
            f.text(min(x+14, 965) if d >= 27 else (x-8 if d == 0 else x), y+26 if below else y-24, t, 14.5, INK, anchor=anc)
    return f

@fig('2-1', '세 변경이 살아 있던 기간')
def b():
    f = Fig(1000, 400); H(f, '세 변경이 살아 있던 기간')
    X = lambda d: 250 + d*13.4          # 3월 1일 = 0, 4월 1일 = 31
    for d, t in ((0, '3월 1일'), (14, '3월 15일'), (31, '4월 1일'), (45, '4월 15일')):
        f.line(X(d), 92, X(d), 345, LINE, 1.5, dash=True); f.text(X(d), 76, t, 14.5, MUTED)
    for y, l, s, e, t1, t2, c, k in ((135, '추론 강도 기본값', 3, 37, '3월 4일', '4월 7일', AS, A), (215, '생각의 기록 비우기', 25, 40, '3월 26일', '4월 10일', SS, S), (295, '답의 길이 제한', 46, 50, '4월 16일', '4월 20일', AS, A)):
        f.text(40, y, l, 17, INK, 700, anchor='start')
        band(f, X(s), y-20, (e-s)*13.4, 40, c, k)
        f.text(X(s)-8, y, t1, 14.5, INK, anchor='end') if s > 10 else f.text(X(s)+12, y, t1, 14.5, INK, anchor='start')
        f.text(X(e)+8, y, t2, 14.5, INK, anchor='start')
    f.text(500, 372, '막대의 왼쪽은 넣은 날, 오른쪽은 되돌리거나 고친 날', 14.5, MUTED)
    return f

@fig('3-1', '모델 이름 아래에 쌓인 다섯 층')
def c():
    f = Fig(1000, 540); H(f, '모델 이름 아래에 쌓인 다섯 층')
    f.box(330, 72, 340, 56, '화면에 보이는 모델 이름', soft=CARD, size=17)
    rows = [('내 지시문', '내가 쓰고 내가 고친다', SS), ('별칭과 모델 버전', '전체 이름을 쓰면 고정된다', SS), ('도구 회사의 지시문과 기본 설정', '일부 설정만 고정된다', CARD), ('토큰을 세는 방식', '모델을 따라간다', AS), ('돌리는 곳의 설정', '제공자를 고를 수는 있다', AS)]
    for i, (l, s, c_) in enumerate(rows):
        f.box(230, 146+i*74, 540, 62, l, s, soft=c_, size=17)
    f.arrow('M150,440 L150,190', width=2.5); f.text(110, 165, '내 손에 가깝다', 15.5, S, 700); 
    f.arrow('M850,190 L850,440', width=2.5); f.text(890, 470, '남의 손에 있다', 15.5, A, 700)
    return f

@fig('4-1', '악성 버전이 올라와 있던 시간과 하루의 기다림')
def d():
    f = Fig(1000, 360); H(f, '악성 버전이 올라와 있던 시간과 하루의 기다림')
    X = lambda h: 220 + h*30.0
    for h in (0, 6, 12, 18, 24):
        f.line(X(h), 100, X(h), 305, LINE, 1.5, dash=True); f.text(X(h), 82, '올라온 때' if h == 0 else f'{h}시간 뒤', 14.5, MUTED)
    for y, l, h, t in ((135, 'axios', 2.9, '약 세 시간'), (200, 'Bitwarden CLI', 1.55, '약 한 시간 반')):
        f.text(200, y, l, 17, INK, 700, anchor='end'); band(f, X(0), y-19, h*30, 38, AS, A); f.text(X(h)+12, y, t, 15, A, 700, anchor='start')
    f.text(200, 268, '하루 기다림', 17, INK, 700, anchor='end'); band(f, X(0), 249, 720, 38, SS, S); f.text(X(12), 268, '이 사이에는 새 버전을 설치하지 않는다', 15.5, INK)
    f.text(500, 336, '두 사건은 다른 날에 일어났고, 올라온 때를 맞추어 겹쳐 놓았다.', 14.5, MUTED)
    return f

@fig('5-1', '연결을 타고 이어진 길')
def e():
    f = Fig(1000, 350); H(f, '연결을 타고 이어진 길')
    X = [24, 220, 416, 612, 808]
    for x, l, s, k in zip(X, ['바깥의 AI 도구', '업무용 구글 계정', 'Vercel 계정', '내부 환경', '환경 변수'], ['직원이 연결해 쓰던 도구', '직원 한 사람의 것', '같은 직원의 것', '회사 안쪽', '고객이 맡겨 둔 값'], [0, 0, 0, 0, 1]):
        f.box(x, 130, 168, 96, l, s, accent=bool(k), size=17)
    for i in range(4): f.arrow(f'M{X[i]+170},178 L{X[i+1]-4},178')
    f.arrow('M206,275 L206,200', accent=True); f.text(206, 298, '넓은 권한을 모두 허용', 15.5, A, 700)
    f.arrow('M794,275 L794,200', accent=True); f.text(794, 298, '읽을 수 있는 값으로 저장', 15.5, A, 700)
    f.text(500, 84, '바깥 도구가 뚫린 뒤, 이어진 연결을 타고 옮겨 갔다', 15.5, MUTED)
    return f

@fig('6-1', '수정이 이용자에게 닿기까지 지나는 길')
def g():
    f = Fig(1000, 450); H(f, '수정이 이용자에게 닿기까지 지나는 길')
    X = [150, 440, 730]
    def row(y, name, labs, cut, note):
        f.text(66, y+40, name, 17, INK, 700, max_w=110)
        for x, (l, s) in zip(X, labs): f.box(x, y, 210, 80, l, s, size=17, soft=SS if x == X[0] else None)
        for i in range(2):
            x1, x2 = X[i]+212, X[i+1]-4
            f.arrow(f'M{x1},{y+40} L{x2},{y+40}', dash=(i == cut))
            if i == cut:
                xm = (x1+x2)/2 - 4
                f.add(f'<circle cx="{xm}" cy="{y+40}" r="17" fill="{AS}" stroke="{A}" stroke-width="2"/>'); f.text(xm, y+41, '×', 22, A, 700)
                f.text(xm, y+112, note, 15.5, A, 700)
    row(95, '리눅스 커널', [('고친 코드', '4월 1일에 본류에 들어감'), ('배포판의 꾸러미', '설치할 수 있는 모양'), ('이용자', '서버를 쓰는 사람')], 0, '공개된 날까지 이어지지 않음')
    f.line(40, 245, 960, 245, dash=True)
    row(280, 'Windows 드라이버', [('고친 코드', '개발자가 준비를 마침'), ('서명', '개발자 계정이 있어야 받음'), ('이용자', '드라이버를 쓰는 사람')], 0, '계정이 정지됨')
    return f

@fig('7-1', '똑같이 병합 완료로 보인 두 결과')
def h():
    f = Fig(1000, 460); H(f, '똑같이 병합 완료로 보인 두 결과')
    for x0, t, miss in ((50, '평소', 0), (530, '4월 23일의 사고', 1)):
        f.text(x0+210, 84, t, 18, INK, 700)
        f.box(x0, 110, 190, 62, '먼저 들어온 변경', soft=SS, size=16); f.box(x0+230, 110, 190, 62, '뒤에 들어온 변경', soft=AS, size=16)
        f.arrow(f'M{x0+95},174 L{x0+95},236'); f.arrow(f'M{x0+325},174 L{x0+325},236')
        band(f, x0, 240, 420, 116, CARD, LINE); f.text(x0+210, 260, '합쳐진 코드', 15, MUTED)
        if miss:
            f.add(f'<rect x="{x0+15}" y="280" width="185" height="58" rx="8" fill="none" stroke="{A}" stroke-width="2" stroke-dasharray="6 5"/>'); f.text(x0+107, 309, '되돌려져 빠짐', 16, A, 700)
        else: band(f, x0+15, 280, 185, 58, SS); f.text(x0+107, 309, '들어 있음', 16, INK, 700)
        band(f, x0+220, 280, 185, 58, AS); f.text(x0+312, 309, '들어 있음', 16, INK, 700)
        band(f, x0+100, 385, 220, 44, S); f.text(x0+210, 407, '화면 표시: 병합 완료', 16, '#ffffff', 700)
    f.line(500, 75, 500, 435, dash=True)
    return f

@fig('8-1', '반나절 이사 연습의 한 바퀴')
def i():
    f = Fig(1000, 440); H(f, '반나절 이사 연습의 한 바퀴')
    P = [(50, 100, '하나를 고른다', '저장소 하나'), (385, 100, '통째로 복제한다', '커밋과 가지가 옮겨 간다'), (720, 100, '거기서 띄워 본다', '여기서 막힌다'), (720, 290, '막힌 곳을 적는다', '설정, 비밀 값, 이슈, 주소'), (385, 290, '할 일로 줄인다', '떠나지 않아도 쓸모 있는 것'), (50, 290, '돌아온다', '아무것도 옮기지 않았다')]
    for k, (x, y, l, s) in enumerate(P): f.box(x, y, 230, 92, l, s, accent=(k == 3), size=18)
    for q in ['M282,146 L381,146', 'M617,146 L716,146', 'M835,194 L835,286', 'M718,336 L619,336', 'M383,336 L284,336']: f.arrow(q)
    f.arrow('M165,288 L165,196', dash=True); f.text(180, 242, '도구가 바뀌면 다시', 15, MUTED, anchor='start')
    return f

if __name__ == '__main__':
    for k, (t, fn) in FIGS.items():
        (OUT / f'fig-{k}.svg').write_text(fn().svg(t), encoding='utf-8')
    print(len(FIGS))
