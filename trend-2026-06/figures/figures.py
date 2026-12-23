import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from figlib import *
from figlib import INK, MUTED, CARD
import figlib as L
OUT = pathlib.Path(__file__).parent
FIGS = {}
A, AS, S, SS = L.ACCENT, L.ACCENT_SOFT, L.SECOND, L.SECOND_SOFT
def fig(i, t):
    def d(fn): FIGS[i] = (t, fn); return fn
    return d
def H(f, s): f.text(f.w/2, 38, s, 21, INK, 700)
def rect(f, x, y, w, h, fill, col, rx=16, dash=False):
    f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{col}" stroke-width="1.8"' + (' stroke-dasharray="6 5"' if dash else '') + '/>')

@fig('1-1', '6월의 모델 하나가 지나온 날짜')
def a():
    f = Fig(1000, 350); H(f, '6월의 모델 하나가 지나온 날짜')
    f.line(70, 175, 930, 175, MUTED, 2.5)
    rect(f, 415, 158, 330, 34, SS, S, 8)
    f.text(580, 175, '접근 제한이 걸린 때', 15, S, 700)
    P = [(100, '6월 9일', '출시', 1), (255, '6월 11일', '알리지 않던 제한을', 1), (415, '6월 12일', '모든 고객에게 차단', 0), (745, '6월 30일', '제한 해제', 0), (900, '7월 1일', '다시 열림', 1)]
    for x, t, s, acc in P:
        f.dot(x, 175, 8, bool(acc)); f.text(x, 125, t, 16, INK, 700); f.text(x, 224, s, 14.5, MUTED)
    f.text(255, 245, '보이게 하겠다고 발표', 14.5, MUTED)
    f.text(900, 245, '새 분류기가 붙음', 14.5, A, 700)
    f.text(500, 312, '날짜는 미국 기준이고, 선 위 간격은 실제 비율과 다르다.', 14, MUTED)
    return f

@fig('2-1', '모델을 둘러싼 여섯 자리')
def b():
    f = Fig(1000, 500); H(f, '모델을 둘러싼 여섯 자리')
    f.box(390, 215, 220, 100, '모델', '가장 자주 바뀐다', soft=SS, size=20)
    P = [(60, 95, '지시', '우리만의 규칙'), (390, 85, '자료', '정의서와 목록'), (720, 95, '도구', '찾고 실행할 수단'), (60, 350, '권한', '막아 둔 곳'), (390, 365, '검증', '틀렸음을 아는 법'), (720, 350, '기록', '왜 이렇게 했는지')]
    for x, y, l, s in P: f.box(x, y, 220, 84, l, s, accent=True, size=18)
    for x1, y1, x2, y2 in [(282, 175, 388, 225), (500, 171, 500, 213), (718, 175, 612, 225), (282, 358, 388, 306), (500, 363, 500, 317), (718, 358, 612, 306)]: f.line(x1, y1, x2, y2, A, 2.2)
    f.text(500, 480, '둘레의 여섯 자리는 천천히 바뀐다', 15, MUTED)
    return f

@fig('3-1', '새 지시 한 줄이 거치는 갈림길')
def c():
    f = Fig(1000, 440); H(f, '새 지시 한 줄이 거치는 갈림길')
    f.box(25, 120, 130, 90, '새 지시', '한 줄', size=17)
    Q = [(200, '빼도 괜찮은가?'), (455, '매번 일어나야 하나?'), (710, '가끔만 필요한가?')]
    for x, l in Q: f.box(x, 120, 205, 90, l, accent=True, size=16.5)
    f.arrow('M157,165 L196,165'); f.arrow('M407,165 L451,165'); f.arrow('M662,165 L706,165')
    f.text(429, 146, '아니오', 13.5, MUTED); f.text(684, 146, '아니오', 13.5, MUTED)
    for x, l, s, so in [(210, '버린다', '들이지 않는다', None), (465, '자동 검사', '도구가 알아서 한다', None), (720, '스킬', '필요할 때 불러온다', None)]:
        f.box(x, 310, 185, 80, l, s, soft=so, size=17); f.arrow(f'M{x+92},212 L{x+92},306'); f.text(x+112, 258, '예', 14.5, A, 700, anchor='start')
    f.arrow('M917,165 L955,165 L955,240'); f.text(936, 146, '아니오', 13.5, MUTED)
    f.text(955, 268, '지시문', 17, S, 700)
    return f

@fig('4-1', '자주 도는 안쪽 검사와 드물게 도는 바깥 확인')
def d():
    f = Fig(1000, 470); H(f, '자주 도는 안쪽 검사와 드물게 도는 바깥 확인')
    rect(f, 40, 80, 560, 330, AS, A)
    f.text(320, 110, '안쪽: 초 단위, 과제 하나에서 수십 번', 16, A, 700)
    f.box(75, 200, 190, 90, '고치기', '에이전트', size=18); f.box(375, 200, 190, 90, '빠른 검사', '모양, 단위 테스트', size=18)
    f.arrow('M170,198 C170,140 470,140 470,196', accent=True); f.arrow('M470,292 C470,350 170,350 170,294', accent=True)
    f.text(320, 370, '실패하면 스스로 다시 고친다', 14.5, MUTED)
    f.box(740, 110, 220, 84, '느린 검사', '분 단위, 실제 화면', soft=SS); f.box(740, 300, 220, 84, '사람의 검토', '시간 단위', soft=SS)
    f.arrow('M602,152 L736,152'); f.text(668, 134, '통과', 14.5, MUTED); f.arrow('M850,196 L850,296')
    f.arrow('M738,342 L604,342', dash=True); f.text(670, 364, '다시 맡김', 14.5, MUTED)
    f.text(500, 442, '바깥에서 잡던 문제를 안쪽으로 옮길수록 사람이 불려 가는 횟수가 줄어든다', 15, MUTED)
    return f

@fig('5-1', '두 겹의 되풀이와 세 출구')
def e():
    f = Fig(1000, 470); H(f, '두 겹의 되풀이와 세 출구')
    rect(f, 40, 85, 330, 320, CARD, A)
    f.text(205, 115, '안에서 도는 되풀이', 16, A, 700)
    for y, l in [(140, '읽기'), (225, '고치기'), (310, '검사')]: f.box(120, y, 170, 58, l, size=17)
    f.arrow('M205,200 L205,221'); f.arrow('M205,285 L205,306'); f.arrow('M118,339 C70,339 70,169 116,169')
    f.box(480, 195, 170, 100, '바깥 판정', '확인을 통과했나', accent=True, size=18)
    f.arrow('M372,270 L476,270'); f.text(424, 292, '멈춤', 14.5, MUTED)
    f.arrow('M476,220 L374,220', accent=True); f.text(424, 200, '다시 시킴', 14.5, A, 700)
    for y, l, s, so in [(90, '완료', '확인을 통과함', AS), (203, '중단', '정한 횟수를 다 씀', None), (316, '사람에게 넘김', '물음까지 함께', SS)]:
        f.box(750, y, 215, 84, l, s, soft=so)
    f.arrow('M652,215 L700,215 L700,132 L746,132'); f.arrow('M652,245 L746,245'); f.arrow('M652,275 L700,275 L700,358 L746,358')
    return f

@fig('6-1', '네 물음으로 나누는 리뷰의 깊이')
def g():
    f = Fig(1000, 450); H(f, '네 물음으로 나누는 리뷰의 깊이')
    f.box(30, 190, 130, 90, '변경 하나', size=17)
    rect(f, 215, 90, 330, 290, AS, A)
    f.text(380, 122, '네 물음', 17, A, 700)
    for i, q in enumerate(['어디까지 번지는가?', '얼마나 오래 살 코드인가?', '몇 사람이 이해해야 하나?', '되돌리기 쉬운가?']):
        f.box(240, 146+i*56, 280, 46, q, size=16, rx=9)
    f.arrow('M162,235 L211,235')
    for y, l, s, so in [(90, '검사만', '사람은 코드를 읽지 않는다', None), (193, '훑어보기', '한 사람', None), (296, '함께 읽기', '개발자 2명', SS)]:
        f.box(690, y, 280, 84, l, s, soft=so, size=18); f.arrow(f'M547,235 L610,235 L610,{y+42} L686,{y+42}' if y != 193 else 'M547,235 L686,235')
    f.text(830, 412, '아래로 갈수록 틀렸을 때의 피해가 크다', 14.5, MUTED)
    return f

@fig('7-1', '모델이 있는 곳만 바꾸는 구조')
def h():
    f = Fig(1000, 440); H(f, '모델이 있는 곳만 바꾸는 구조')
    rect(f, 40, 85, 430, 300, AS, A)
    f.text(255, 115, '그대로 두는 것', 16, A, 700)
    for x, y, l in [(65, 145, '지시'), (265, 145, '검증'), (65, 235, '기록'), (265, 235, '도구')]: f.box(x, y, 180, 70, l, size=18)
    f.text(255, 345, '모델이 바뀌어도 우리 쪽에 남는다', 14.5, MUTED)
    f.box(530, 190, 150, 90, '모델 주소', '주소와 설정만 바뀐다', soft=SS, size=17)
    f.arrow('M472,235 L526,235')
    f.box(760, 95, 210, 90, '인터넷 모델', '거대하고, 멀리 있다'); f.box(760, 285, 210, 90, '로컬 모델', '작고, 내 컴퓨터에 있다', accent=True)
    f.arrow('M682,220 L720,220 L720,140 L756,140'); f.arrow('M682,250 L720,250 L720,330 L756,330', accent=True, dash=True)
    return f

@fig('8-1', '점수 하나가 만들어지는 길')
def i():
    f = Fig(1000, 400); H(f, '점수 하나가 만들어지는 길')
    X = [25, 185, 345, 505, 665, 845]
    N = [('문제', '무엇을 시켰나?'), ('모델', '외운 답은 아닌가?'), ('도구', '무엇에 넣어 돌렸나?'), ('시간', '얼마나 주었나?'), ('채점', '무엇을 맞았다고 했나?')]
    for x, (l, q) in zip(X, N):
        f.box(x, 130, 130, 74, l, size=18, accent=(l == '모델')); f.line(x+65, 206, x+65, 252, L.LINE, 2, dash=True)
        f.text(x+65, 285, q, 15, MUTED, max_w=125)
    for j in range(5): f.arrow(f'M{X[j]+132},167 L{X[j+1]-4},167')
    f.box(845, 118, 130, 98, '점수', soft=SS, size=22)
    f.text(910, 285, '누가 냈나?', 15, S, 700)
    f.text(500, 365, '모델 이름 옆에 적히지만 모델 혼자 만들지 않는다', 15, MUTED)
    return f

@fig('9-1', '모델이 빠져도 서 있어야 할 겹')
def j():
    f = Fig(1000, 520); H(f, '모델이 빠져도 서 있어야 할 겹')
    R = [('사람과의 약속', '9장', SS, S), ('리뷰', '6장', CARD, A), ('되풀이의 출구', '5장', AS, A), ('검증', '4장', CARD, A), ('지시', '3장', AS, A)]
    for k, (l, c, fill, col) in enumerate(R):
        x = 60 + k*62; y = 75 + k*37
        rect(f, x, y, 1000-2*x, 425-2*k*37, fill, col, 18)
        f.text(500, y+20, f'{l}  ({c})', 16, col, 700)
    rect(f, 390, 262, 220, 52, CARD, MUTED, 12, dash=True)
    f.text(500, 288, '모델 (1장, 7장, 8장)', 16, INK, 700)
    return f

if __name__ == '__main__':
    for k, (t, fn) in FIGS.items():
        (OUT / f'fig-{k}.svg').write_text(fn().svg(t), encoding='utf-8')
    print(len(FIGS))
