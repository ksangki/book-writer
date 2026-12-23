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
def H(f, s, x=None, y=38): f.text(x or f.w/2, y, s, 20, INK, 700)
def X(f, x, y): f.text(x, y, '×', 34, S, 700)

@fig('1-1', '여섯으로 나눈 길과 하나가 도구를 부르는 길')
def a():
    f = Fig(1000, 520)
    H(f, '여섯으로 나눈 길', 250); H(f, '하나가 도구를 부르는 길', 750)
    f.line(500, 20, 500, 500, dash=True)
    P = [(40, 80, '접수 분류'), (270, 80, '주문 조회'), (270, 200, '정책 확인'), (40, 200, '결함 조사'), (40, 320, '답변 작성'), (270, 320, '검토')]
    for x, y, l in P: f.box(x, y, 190, 72, l)
    for d in ['M232,116 L266,116', 'M365,154 L365,196', 'M268,236 L234,236', 'M135,274 L135,316', 'M232,356 L266,356']: f.arrow(d)
    f.text(250, 450, '화살표마다 요약해 넘기고 다시 읽는다', 16, S, 700)
    f.box(600, 80, 300, 84, '문의 에이전트', '읽고 판단하고 답을 쓴다', accent=True, size=19)
    for x, l in [(530, '주문 조회'), (685, '정책 확인'), (840, '지난 문의')]:
        f.box(x, 300, 130, 72, l, '도구', size=16); f.arrow(f'M{750+(x-685)*0.6},168 L{x+65},296', both=True)
    f.text(750, 450, '도구는 남고 오가는 상대는 없다', 16, A, 700)
    return f

@fig('2-1', '직함으로 자른 선과 자료로 자른 선')
def b():
    f = Fig(1000, 640)
    H(f, '직함으로 자르면'); 
    for x, l in [(90, '기획 담당'), (390, '작성 담당'), (690, '검토 담당')]:
        f.box(x, 70, 220, 64, l); f.box(x, 190, 220, 64, '같은 문의와 주문 정보', soft=SS, size=16); f.arrow(f'M{x+110},188 L{x+110},138')
    for x in (312, 612): f.arrow(f'M{x},102 L{x+74},102')
    f.text(500, 285, '셋이 같은 것을 다시 읽는다', 16, S, 700)
    f.line(40, 325, 960, 325, dash=True)
    H(f, '자료로 자르면', y=360)
    f.box(140, 395, 280, 70, '문의 에이전트', accent=True); f.box(580, 395, 280, 70, '결함 조사 에이전트', accent=True)
    f.box(140, 520, 280, 64, '문의, 주문 정보, 정책', size=16); f.box(580, 520, 280, 64, '상품 설명서, 지난 결함', size=16)
    f.arrow('M280,518 L280,469'); f.arrow('M720,518 L720,469')
    f.arrow('M576,430 L424,430', accent=True, label='짧은 결론만', lx=500, ly=408)
    f.text(500, 615, '읽는 자료가 겹치지 않는다', 16, A, 700)
    return f

@fig('3-1', '넘길 때 사라지는 것과 쪽지가 붙드는 것')
def c():
    f = Fig(1000, 560); its = ['결론', '확인한 것', '확인 못 한 것', '혼자 정한 것', '다음 사람']
    H(f, '한 줄로 답할 때')
    def col(x, y, keep, acc):
        for i, t in enumerate(its):
            on = i in keep
            f.box(x, y+i*36, 190, 31, t if on else '', soft=(AS if acc else CARD) if on else L.PAPER, size=15, rx=6)
    f.text(70, 160, '결함 조사', 16, INK, 700); f.text(935, 160, '문의', 16, INK, 700)
    col(140, 70, range(5), 0); col(680, 70, [0], 0); f.arrow('M336,86 L674,86', label='결론 한 줄', lx=505, ly=68)
    for i in range(1, 5): f.line(336, 86+i*36, 470, 86+i*36, S, 2, True); X(f, 490, 87+i*36)
    f.line(40, 280, 960, 280, dash=True); H(f, '쪽지로 답할 때', y=312)
    f.text(70, 430, '결함 조사', 16, INK, 700); f.text(935, 430, '문의', 16, INK, 700)
    col(140, 340, range(5), 0); col(410, 340, range(5), 1); col(680, 340, range(5), 0)
    for i in range(5): f.arrow(f'M334,{356+i*36} L406,{356+i*36}', accent=True); f.arrow(f'M604,{356+i*36} L676,{356+i*36}', accent=True)
    f.text(505, 542, '쪽지의 칸', 16, A, 700)
    return f

@fig('4-1', '만드는 쪽의 폭과 받는 쪽의 폭')
def d():
    f = Fig(1000, 440)
    H(f, '만드는 폭', 150); H(f, '기다리는 줄', 460); H(f, '받는 문', 705); H(f, '원본', 890)
    for y, l in [(80, '에이전트 1'), (200, '에이전트 2'), (320, '에이전트 3')]:
        f.box(50, y, 200, 74, l, accent=True); f.arrow(f'M254,{y+37} L338,{237+(y-200)*0.35:.0f}', accent=True)
    for i in range(4):
        for j in range(3): f.add(f'<rect x="{350+i*58}" y="{160+j*52}" width="48" height="42" rx="6" fill="{SS}" stroke="{S}" stroke-width="1.5"/>')
    f.text(460, 345, '기다리는 동안에도 낡는다', 16, S, 700)
    f.add(f'<rect x="680" y="70" width="50" height="135" rx="6" fill="{INK}"/><rect x="680" y="269" width="50" height="135" rx="6" fill="{INK}"/>')
    f.arrow('M588,237 L812,237'); f.box(820, 192, 140, 90, '합친 결과')
    f.text(705, 425, '사람 한 명이 읽는다', 15, MUTED)
    return f

@fig('5-1', '검토 에이전트에게 열린 길과 끊은 길')
def e():
    f = Fig(1000, 520)
    f.box(50, 60, 230, 84, '만든 에이전트'); f.box(50, 330, 230, 84, '결과물과 기준', '초안, 정책, 쪽지')
    f.box(560, 195, 240, 96, '검토 에이전트', '읽고 견주기만 한다', accent=True)
    f.arrow('M165,148 L165,326')
    f.arrow('M284,350 C420,340 470,300 556,262', accent=True); f.text(385, 300, '읽는다', 15, A, 700)
    f.line(284, 100, 395, 140, S, 2.5, True); X(f, 415, 147); f.line(436, 154, 556, 212, S, 2.5, True)
    f.text(470, 105, '왜 이렇게 만들었나', 15.5, S, 700)
    f.line(620, 295, 520, 380, S, 2.5, True); X(f, 500, 398); f.line(480, 402, 284, 394, S, 2.5, True)
    f.text(500, 440, '고치기', 15.5, S, 700)
    f.box(775, 60, 190, 72, '판정과 근거'); f.arrow('M735,192 L835,136', accent=True)
    f.box(775, 400, 190, 76, '사람'); f.arrow('M735,295 L845,396', accent=True); f.text(880, 340, '판정이 갈릴 때', 15, A, 700)
    return f

@fig('6-1', '팀마다 따로 이은 선과 한 곳에 모은 선')
def g():
    f = Fig(1000, 500)
    H(f, '따로 이을 때', 250); H(f, '한 곳에 모을 때', 750); f.line(500, 20, 500, 480, dash=True)
    def key(x, y): f.add(f'<circle cx="{x}" cy="{y}" r="8" fill="none" stroke="{S}" stroke-width="3.5"/><path d="M{x+8},{y} L{x+27},{y} M{x+19},{y} L{x+19},{y+8} M{x+26},{y} L{x+26},{y+8}" stroke="{S}" stroke-width="3.5" fill="none"/>')
    ag = ['문의', '재고', '결함 조사']; sy = ['주문', '재고 시스템', '설명서']
    for i in range(3):
        f.box(30+i*155, 80, 130, 90, '', size=16); f.text(95+i*155, 108, ag[i], 16, INK, 700); key(84+i*155, 142)
        f.box(30+i*155, 340, 130, 66, sy[i], size=16)
        f.box(530+i*155, 80, 130, 66, ag[i], size=16); f.box(530+i*155, 340, 130, 66, sy[i], size=16)
        f.arrow(f'M{595+i*155},150 L{690+i*60},202'); f.arrow(f'M{690+i*60},284 L{595+i*155},336')
        for j in range(3): f.arrow(f'M{95+i*155},174 L{95+j*155+(i-1)*14},336')
    f.box(640, 206, 220, 76, '', accent=True); f.text(735, 244, '연결 지점', 18, INK, 700); key(800, 242)
    f.text(250, 450, '열쇠가 상자마다 들어 있다', 16, S, 700); f.text(750, 450, '열쇠는 가운데 하나뿐이다', 16, A, 700)
    return f

@fig('7-1', '각자의 막힌 길이 부탁으로 이어질 때')
def h():
    f = Fig(1000, 560)
    def row(y, join):
        f.box(40, y, 170, 80, '고객 정보'); f.box(270, y, 180, 80, '문의 에이전트', accent=True, size=16)
        f.box(550, y, 190, 80, '결함 조사 에이전트', accent=True, size=16); f.box(810, y, 150, 80, '회사 바깥')
        f.arrow(f'M214,{y+40} L266,{y+40}', accent=True); f.arrow(f'M744,{y+40} L806,{y+40}', accent=True)
    H(f, '하나씩 보면'); row(80, 0)
    f.line(360, 164, 360, 205, S, 2.5, True); X(f, 360, 217); f.text(360, 246, '바깥으로 가는 길 없음', 15, S, 700)
    f.line(645, 164, 645, 205, S, 2.5, True); X(f, 645, 217); f.text(645, 246, '고객 정보를 읽는 길 없음', 15, S, 700)
    f.line(40, 285, 960, 285, dash=True)
    H(f, '이어 놓으면', y=322); row(365, 1)
    f.add(f'<path d="M454,405 L545,405" stroke="{S}" stroke-width="5" fill="none"/>'); f.text(500, 385, '부탁', 16, S, 700)
    f.add(f'<path d="M125,448 L125,490 L885,490 L885,452" stroke="{S}" stroke-width="3" fill="none" stroke-dasharray="7 5"/><path d="M877,462 L885,448 L893,462z" fill="{S}"/>')
    f.text(500, 520, '옆길: 고객 정보가 허락 없이 바깥으로 나간다', 16, S, 700)
    return f

@fig('8-1', '허락한 연결 하나로 두 요청이 지나가는 모습')
def i():
    f = Fig(1000, 430)
    f.box(40, 90, 210, 70, '허락한 요청', '지표를 보낸다', accent=True); f.box(40, 250, 210, 70, '얹힌 요청', '주소를 대신 열어 달라', soft=SS)
    f.add(f'<rect x="420" y="60" width="46" height="110" rx="6" fill="{INK}"/><rect x="420" y="240" width="46" height="110" rx="6" fill="{INK}"/>')
    f.text(443, 380, '방화벽', 16, INK, 700)
    f.add(f'<path d="M254,125 C320,125 330,196 390,196 L586,196" stroke="{A}" stroke-width="4" fill="none"/><path d="M254,285 C320,285 330,212 390,212 L586,212" stroke="{S}" stroke-width="4" fill="none" stroke-dasharray="8 5"/>')
    f.box(590, 150, 180, 110, '지표 서비스', '받은 주소를 연다')
    f.add(f'<path d="M774,212 L838,212" stroke="{S}" stroke-width="4" fill="none" stroke-dasharray="8 5"/><path d="M836,203 L852,212 L836,221z" fill="{S}"/>')
    f.box(855, 160, 120, 90, '인터넷', soft=SS)
    f.text(530, 168, '같은 문', 15.5, INK, 700)
    f.text(680, 310, '어디로 가는지만 보면 둘 다 통과한다', 16, S, 700)
    return f

@fig('9-1', '에이전트 셋과 사람, 공용 연결의 자리')
def j():
    f = Fig(1000, 610)
    f.add(f'<rect x="30" y="60" width="700" height="400" rx="16" fill="none" stroke="{A}" stroke-width="2" stroke-dasharray="7 6"/>'); f.text(380, 38, '고객지원팀', 17, A, 700)
    f.box(70, 100, 200, 80, '문의 에이전트', accent=True); f.box(490, 100, 200, 80, '결함 조사 에이전트', accent=True, size=16)
    f.arrow('M274,125 L486,125'); f.arrow('M486,158 L274,158'); f.box(345, 112, 70, 58, '쪽지', soft=SS, size=15, rx=6)
    f.box(70, 330, 200, 80, '검토 에이전트', accent=True); f.arrow('M170,184 L170,326', label='초안', lx=200, ly=255)
    f.box(490, 330, 200, 80, '고객지원팀장', '사람이 확정한다', soft=SS); f.arrow('M274,370 L486,370', label='판정과 근거', lx=380, ly=350)
    f.arrow('M694,370 L816,370', accent=True); f.box(820, 330, 150, 80, '고객')
    f.box(810, 100, 160, 80, '재고 에이전트'); f.text(890, 78, '물류팀', 15, MUTED)
    f.box(40, 510, 950, 66, '공용 연결: 주문 조회', '읽기만, 열쇠는 한 곳')
    f.arrow('M68,140 L50,140 L50,506', dash=True)
    f.arrow('M972,140 L984,140 L984,506', dash=True)
    return f

if __name__ == '__main__':
    for k, (t, fn) in FIGS.items(): (OUT/f'fig-{k}.svg').write_text(fn().svg(t), encoding='utf-8')
    print(len(FIGS))
