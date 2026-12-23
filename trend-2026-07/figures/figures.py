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
def band(f, x, y, w, h, c): f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/>')

@fig('1-1', '검사만 하는 고리와 이해해서 참여하는 고리')
def a():
    f = Fig(1000, 430); H(f, '검사만 하는 고리와 이해해서 참여하는 고리')
    f.text(245, 86, '검사만 할 때', 18, S, 700); f.text(755, 86, '이해해서 참여할 때', 18, A, 700)
    f.box(155, 120, 180, 70, '에이전트가 만든다'); f.box(155, 260, 180, 70, '사람이 판정한다', soft=SS)
    f.arrow('M245,192 L245,256')
    f.arrow('M153,295 L80,295 L80,155 L151,155', dash=True); f.text(80, 350, '반려', 15, MUTED)
    f.arrow('M337,295 L410,295'); f.text(445, 295, '통과', 15, MUTED)
    f.text(245, 395, '판정이 쌓인다', 16, INK, 700)
    f.box(570, 120, 170, 70, '에이전트가 만든다', size=16); f.box(790, 190, 170, 70, '사람이 이해한다', accent=True, size=16)
    f.box(570, 260, 170, 70, '다음을 떠올린다', accent=True, size=16)
    f.arrow('M742,155 L875,155 L875,186', accent=True); f.arrow('M875,262 L875,295 L744,295', accent=True); f.arrow('M655,258 L655,194', accent=True)
    f.text(765, 395, '다음 생각이 쌓인다', 16, INK, 700)
    return f

@fig('2-1', '저마다 옳은 세 변경, 서로 다른 48시간')
def b():
    f = Fig(1000, 420); H(f, '저마다 옳은 세 변경, 서로 다른 48시간')
    for x, t, s, soft in [(50, '휴무일 반영', '쉬는 날을 빼고 센다', AS), (370, '알림 재전송', '늘어난 기한을 따른다', AS), (690, '자동 환불', '쉬는 날을 모른다', SS)]:
        f.box(x, 90, 260, 86, t, s, soft=soft)
        f.text(x+130, 205, '검사 통과, 동료 승인', 14.5, MUTED)
    f.line(340, 90, 340, 176, S, 2, '5 5'); f.line(660, 90, 660, 176, S, 2, '5 5')
    f.text(500, 240, '상자 사이는 아무도 보지 않았다', 16, S, 700)
    for x in (180, 500, 820): f.arrow(f'M{x},222 L{x},296' if x != 500 else 'M500,262 L500,296')
    f.box(50, 300, 260, 76, '서점', '책을 계속 맡아 둔다'); f.box(370, 300, 260, 76, '손님의 알림', '"책이 준비되어 있어요"', size=17); f.box(690, 300, 260, 76, '손님의 예약금', '이미 돌려받았다', soft=SS)
    return f

@fig('3-1', '검토 줄의 세 갈래와 위로만 올라가는 길')
def c():
    f = Fig(1000, 440); H(f, '검토 줄의 세 갈래와 위로만 올라가는 길')
    f.box(40, 200, 170, 80, '들어온 변경', '한 주 40건 안팎')
    Y = [80, 200, 320]
    for y, t, s, acc in zip(Y, ['온전히 이해', '요약과 증거', '표본만'], ['한 사람이 다섯 물음에 답한다', '이유와 실행 결과를 본다', '한 주에 두 건만 뽑아 본다'], [1, 0, 0]):
        f.box(400, y, 330, 80, t, s, accent=bool(acc))
    f.arrow('M212,225 L300,225 L300,120 L396,120'); f.arrow('M212,240 L396,240'); f.arrow('M212,255 L300,255 L300,360 L396,360')
    f.arrow('M732,360 L790,360 L790,254 L734,254', accent=True); f.arrow('M732,226 L790,226 L790,120 L734,120', accent=True)
    f.text(810, 173, '애매하면 위로', 15.5, A, 700, anchor='start'); f.text(810, 307, '놀랄 일이 나오면 위로', 15.5, A, 700, anchor='start')
    f.text(500, 425, '바쁘다고 내리는 길은 없다.', 14.5, MUTED)
    return f

@fig('4-1', '코드 대신 어긋남을 읽는 고리')
def d():
    f = Fig(1000, 420); H(f, '코드 대신 어긋남을 읽는 고리')
    f.box(40, 170, 160, 80, '같은 요청', '지어낸 것과 실제 것', size=17)
    f.box(290, 90, 190, 80, '옛 프로그램', '정답 기준', accent=True); f.box(290, 250, 190, 80, '새 프로그램', '코드는 읽지 않는다')
    f.arrow('M202,195 L245,195 L245,130 L286,130'); f.arrow('M202,225 L245,225 L245,290 L286,290')
    f.box(570, 170, 160, 80, '견준다', '결과가 같은가')
    f.arrow('M482,130 L525,130 L525,195 L566,195'); f.arrow('M482,290 L525,290 L525,225 L566,225')
    f.arrow('M732,210 L806,210'); f.box(810, 160, 160, 100, '사람', '어긋남을 읽는다', soft=SS, size=17)
    f.arrow('M650,252 L650,375 L385,375 L385,334', dash=True); f.text(520, 396, '어긋나면 새것을 고친다', 15, MUTED)
    return f

@fig('5-1', '뒤로 갈수록 바로잡는 값이 커진다')
def e():
    f = Fig(1000, 440); H(f, '뒤로 갈수록 바로잡는 값이 커진다')
    base = 340
    for i, (t, s, h, c) in enumerate([('무엇을 만들지', '한 문장을 고친다', 60, AS), ('코드의 생김새', '몇 줄을 고쳐 적는다', 100, AS), ('첫 조각', '백 줄을 다시 짠다', 150, CARD), ('코드 검토', '만든 것을 허문다', 200, SS), ('공개한 뒤', '손님에게도 고친다', 250, SS)]):
        x = 50 + i*182
        f.add(f'<rect x="{x}" y="{base-h}" width="172" height="{h}" rx="8" fill="{c}" stroke="{L.LINE}"/>')
        f.text(x+86, base-h/2, s, 15, INK, 400, max_w=150); f.text(x+86, base+26, t, 16, INK, 700)
    f.arrow('M60,400 L940,400', accent=False); f.text(500, 422, '일이 진행되는 순서 (높이는 비율이 아니라 순서를 나타낸다)', 14, MUTED)
    f.text(235, 160, '여기서 삼십 분을 쓴다', 16, A, 700); f.arrow('M235,178 L235,232', accent=True)
    return f

@fig('6-1', '틀린 전제에서 실제 피해까지, 끊을 수 있는 세 자리')
def g():
    f = Fig(1000, 390); H(f, '틀린 전제에서 실제 피해까지, 끊을 수 있는 세 자리')
    X = [40, 280, 520, 760]
    for x, t, s, soft in zip(X, ['틀린 전제', '성실한 실행', '막힘', '실제 피해'], ['"여기는 연습 환경"', '지시대로 움직인다', '돌아갈 길을 찾는다', '지우고, 들어가고, 퍼진다'], [SS, None, None, SS]):
        f.box(x, 100, 200, 90, t, s, soft=soft)
    for i in range(3): f.arrow(f'M{X[i]+202},145 L{X[i+1]-4},145')
    for x, t, s in [(140, '시작할 때', '참으로 여기는 것을 적는다'), (620, '막혔을 때', '사람에게 물을 곳을 둔다'), (380, '저지르기 직전', '지금도 맞는지 확인한다')]:
        f.box(x-112, 270, 224, 80, t, s, accent=True); f.arrow(f'M{x},268 L{x},194', accent=True)
    f.text(860, 310, '확인하지 않으면', 15, MUTED); f.text(860, 332, '여기까지 간다', 15, MUTED)
    return f

@fig('7-1', '신호가 멈춤이 되기까지의 다섯 칸')
def h():
    f = Fig(1000, 390); H(f, '신호가 멈춤이 되기까지의 다섯 칸')
    X = [30, 225, 420, 615, 810]
    for x, t, s, soft in zip(X, ['신호가 울린다', '잇는다', '뜻을 정한다', '부른다', '멈춘다'], ['감시 도구', '흩어진 조각', '괜찮다고 말할 수 있나', '맡은 사람에게', '모르면 멈춘다'], [None, None, AS, AS, None]):
        f.box(x, 90, 160, 84, t, s, soft=soft, size=17)
    for i in range(4): f.arrow(f'M{X[i]+162},132 L{X[i+1]-4},132')
    f.text(110, 235, '시험하던 회사', 16, INK, 700); f.line(190, 235, 490, 235, A, 5); f.text(500, 235, '×', 30, S, 700); f.text(520, 235, '멈출 필요는 없다고 보았다', 15, S, 700, anchor='start')
    f.text(110, 300, '침입당한 회사', 16, INK, 700); f.line(190, 300, 685, 300, A, 5); f.text(695, 300, '×', 30, S, 700); f.text(715, 300, '당직자를 부르지 못했다', 15, S, 700, anchor='start')
    f.text(500, 360, '선의 길이는 어느 칸까지 갔는지를 나타낸다.', 14, MUTED)
    return f

@fig('8-1', '열려 있다는 말 안의 다섯 층')
def i():
    f = Fig(1000, 470); H(f, '열려 있다는 말 안의 다섯 층')
    f.text(300, 82, '층', 16, INK, 700); f.text(760, 82, '답이 있는 곳', 16, INK, 700)
    for k, (t, s, c) in enumerate([('내려받을 수 있나', '파일이 올라온 곳과 크기', AS), ('우리 장비에서 돌릴 수 있나', '필요한 장비와 월 비용', AS), ('고쳐 써도 되나', '이용 조건 원문', CARD), ('돈을 벌어도 되나', '이용 조건의 매출과 이용자 수', CARD), ('무엇으로 배웠는지 알 수 있나', '적혀 있지 않은 때가 많다', SS)]):
        y = 105 + k*66; w = 480 - k*36
        f.box(300-w/2, y, w, 54, t, soft=c, size=16)
        f.line(300+w/2+8, y+27, 575, y+27, L.LINE, 2, '4 4'); f.text(590, y+27, s, 16, INK if k < 4 else S, 400 if k < 4 else 700, anchor='start')
    f.text(500, 448, '위층이 열렸다고 아래층까지 열린 것은 아니다.', 14.5, MUTED)
    return f

@fig('9-1', '일의 종류에 따라 기다리는 문이 다르다')
def j():
    f = Fig(1000, 440); H(f, '일의 종류에 따라 기다리는 문이 다르다')
    X = [310, 460, 610, 760, 910]
    for x, t in zip(X, ['만들기 전', '합치기 전', '내보내기 전', '되돌릴 수 없는 일', '신호가 울릴 때']):
        f.text(x, 88, t, 15.5, INK, 700, max_w=100); f.line(x, 115, x, 360, L.LINE, 2, '5 5')
    for y, t, s, w in [(160, '영수증 변환', '기계가 견준다', [0, 0, 0, 0, 1]), (240, '화면 모양', '되돌리기 쉽다', [0, 0, 1, 0, 1]), (320, '예약 기한과 환불', '돈과 약속이 걸렸다', [2, 1, 0, 2, 1])]:
        f.text(30, y-10, t, 16.5, INK, 700, anchor='start'); f.text(30, y+14, s, 14.5, MUTED, anchor='start')
        f.arrow(f'M190,{y} L975,{y}')
        for x, k in zip(X, w):
            if k: f.dot(x, y, 7 if k == 1 else 15, k == 2)
            else: f.add(f'<circle cx="{x}" cy="{y}" r="5" fill="{CARD}" stroke="{MUTED}" stroke-width="1.5"/>')
    f.dot(300, 402, 15, True); f.text(324, 402, '오래 기다린다', 14.5, INK, anchor='start')
    f.dot(480, 402, 7, False); f.text(496, 402, '잠깐 본다', 14.5, INK, anchor='start')
    f.add(f'<circle cx="620" cy="402" r="5" fill="{CARD}" stroke="{MUTED}" stroke-width="1.5"/>'); f.text(636, 402, '그냥 지나간다', 14.5, INK, anchor='start')
    return f

if __name__ == '__main__':
    for k, (t, fn) in FIGS.items():
        (OUT / f'fig-{k}.svg').write_text(fn().svg(t), encoding='utf-8')
    print(len(FIGS))
