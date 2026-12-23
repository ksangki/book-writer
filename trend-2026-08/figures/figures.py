"""본문 그림 9장. BOOK_MANIFEST=trend-2026-08/book_manifest.json python3 trend-2026-08/figures/figures.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from figlib import *
import figlib as L
OUT = pathlib.Path(__file__).parent
A, AS, S, SS = L.ACCENT, L.ACCENT_SOFT, L.SECOND, L.SECOND_SOFT
INK, MUTED, LINE, CARD = L.INK, L.MUTED, L.LINE, L.CARD
FIGS = {}

def fig(k, t):
    def d(fn): FIGS[k] = (t, fn); return fn
    return d

def H(f, s): f.text(f.w / 2, 38, s, 21, INK, 700)
def rect(f, x, y, w, h, fill, stroke=LINE, sw=1.8, rx=10):
    f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

@fig('1-1', '한 줄 부탁이 다섯 번의 요청이 되는 동안 짐이 불어나는 모습')
def f11():
    f = Fig(1000, 560); H(f, '부탁은 한 번, 실려 가는 대화는 다섯 번')
    names = ['파일 찾기', '파일 읽기', '고치기', '테스트 실행', '결과 확인']; base = 440
    prev = 40; new = [50, 60, 40, 60, 40]
    for i, n in enumerate(names):
        x = 90 + i * 172
        rect(f, x, base - prev, 120, prev, SS, S, 1.8, 4)
        rect(f, x, base - prev - new[i], 120, new[i], A, A, 1.8, 4)
        f.text(x + 60, base + 26, f'요청 {i+1}', 16, INK, 700); f.text(x + 60, base + 50, n, 15, MUTED)
        prev += new[i]
    f.line(70, base, 930, base, INK, 2)
    rect(f, 90, 84, 22, 22, A, A, 1, 3); f.text(122, 96, '이번 요청에서 새로 생긴 내용', 15.5, INK, 400, anchor='start')
    rect(f, 90, 118, 22, 22, SS, S, 1.5, 3); f.text(122, 130, '다시 실려 가는 앞의 대화', 15.5, INK, 400, anchor='start')
    f.text(500, 530, '막대의 높이는 설명을 위한 것이며 측정값이 아니다', 14.5, MUTED)
    return f

@fig('2-1', '후보를 네 번 거르고 남은 것 가운데 값으로 고르는 순서')
def f21():
    f = Fig(1000, 520); H(f, '값은 네 번째에 본다')
    st = [('능력 시험', '우리 업무로 만든 문항'), ('대표 사례', '꼭 풀어야 할 것'), ('재발 방지', '고친 잘못을 되풀이하지 않는가'), ('비용과 속도', '남은 후보끼리 견준다')]
    for i, (a, b) in enumerate(st):
        x = 40 + i * 236; h = 250 - i * 45; y = 215 - h / 2; last = i == 3
        rect(f, x, y, 200, h, AS if last else CARD, A if last else LINE, 2.5 if last else 1.8, 12)
        f.block(x + 100, 215 - 42, [(a, 19, INK, 700, 180), (b, 15, MUTED, 400, 170)])
        if i < 3:
            f.arrow(f'M{x+202},215 L{x+232},215')
            f.arrow(f'M{x+100},{y+h+4} L{x+100},404', dash=True)
            f.text(x + 100, 424, '넘지 못하면 탈락', 14.5, MUTED)
    f.arrow('M848,276 L848,404', accent=True); f.text(848, 424, '기본값으로 정한다', 15.5, A, 700)
    f.text(500, 482, '앞의 세 칸을 통과했기에 마지막 칸에서 값으로 고를 수 있다', 16, INK)
    return f

@fig('3-1', '80%의 알림과 100%의 차단이 서로 다른 곳으로 이어지는 길')
def f31():
    f = Fig(1000, 540); H(f, '알림은 사람에게, 차단은 호출에 닿는다')
    f.box(40, 220, 170, 110, '쌓이는 비용', '사람별, 일별로 센다', size=18)
    f.box(290, 100, 170, 100, '80%', '알림 한도', soft=SS, size=22)
    f.box(290, 350, 170, 100, '100%', '하드 한도', accent=True, size=22)
    f.arrow('M212,255 L286,165'); f.arrow('M212,295 L286,390', accent=True)
    f.box(540, 100, 180, 100, '사람이 읽는다', '하던 일을 매듭짓는다', size=18)
    f.box(540, 350, 180, 100, '호출이 멈춘다', '새 요청을 거절한다', size=18)
    f.arrow('M462,150 L536,150'); f.arrow('M462,400 L536,400', accent=True)
    f.box(800, 100, 165, 100, '금액을 조정', '정한 사람이 푼다', size=18)
    f.box(800, 350, 165, 100, '대신할 길', '사람이 이어받는다', size=18)
    f.arrow('M722,150 L796,150'); f.arrow('M722,400 L796,400', accent=True)
    f.arrow('M630,204 L630,346', dash=True)
    f.text(646, 275, '읽을 사람이 없으면 아래 길만 남는다', 15, MUTED, 400, anchor='start')
    f.text(500, 502, '두 길의 끝을 모두 정해야 한도 하나가 완성된다', 16, INK)
    return f

@fig('4-1', '끊어진 두 벌의 기록을 호출 번호와 이름표로 잇는 모습')
def f41():
    f = Fig(1000, 580); H(f, '이름을 실어 보내면 두 기록이 이어진다')
    for y, t in ((80, '이름표가 없을 때'), (325, '이름표를 실어 보낼 때')):
        f.text(40, y + 8, t, 17, INK, 700, anchor='start')
    y = 110
    f.box(40, y, 250, 150, '통로의 기록', '도현, 하린, 분류 에이전트', size=18)
    f.box(710, y, 250, 150, '클라우드의 기록', '통로, 통로, 통로', size=18)
    f.line(300, y + 75, 700, y + 75, MUTED, 2, True)
    f.box(380, y + 35, 240, 80, '시각과 토큰 수로 짐작', None, size=16)
    y = 355
    f.box(40, y, 250, 150, '통로의 기록', '도현, 하린, 분류 에이전트', size=18, soft=SS)
    f.box(710, y, 250, 150, '클라우드의 기록', '도현, 하린, 분류 에이전트', size=18, soft=SS)
    f.arrow(f'M294,{y+75} L706,{y+75}', accent=True, both=True)
    f.box(380, y + 25, 240, 100, '호출 번호로 맞춘다', '사용자, 팀, 키', accent=True, size=17)
    f.line(40, 292, 960, 292, LINE, 1.8)
    f.text(500, 548, '이름은 한도를 걸 수 있게 해 주는 전제 조건이다', 16, INK)
    return f

@fig('5-1', '세 가지 물음으로 통로의 모양을 고르는 길')
def f51():
    f = Fig(1000, 600); H(f, '문을 세우기 전에 세 가지를 묻는다')
    q = [('모든 호출이 한 경로를 지나는가', '아니다', '흩어진 길부터 모은다'),
         ('몇 분의 공백을 견딜 수 없는가', '견딜 수 있다', '기록을 모아 뒤늦게 차단'),
         ('검사, 실시간 통제, 성과 관리가 모두 필요한가', '아니다', '더 가벼운 길을 다시 본다')]
    for i, (a, no, r) in enumerate(q):
        y = 80 + i * 130
        f.box(60, y, 430, 84, a, None, size=18)
        f.arrow(f'M494,{y+42} L666,{y+42}', dash=True); f.text(580, y + 24, no, 15, MUTED)
        f.box(670, y, 280, 84, r, None, soft=SS, size=16.5)
        f.arrow(f'M275,{y+86} L275,{y+126}', accent=(i == 2)); f.text(294, y + 107, '그렇다', 15, A if i == 2 else MUTED, 700 if i == 2 else 400, anchor='start')
    f.box(60, 470, 430, 90, '게이트웨이를 세운다', '지킬 사람의 이름을 적은 뒤에', accent=True, size=19)
    f.arrow('M494,515 L666,515', dash=True); f.text(580, 497, '적을 이름이 없다', 15, MUTED)
    f.box(670, 473, 280, 84, '아직 세울 때가 아니다', None, soft=SS, size=16.5)
    return f

@fig('6-1', '되돌릴 수 있는지와 어디까지 닿는지로 나눈 세 갈래')
def f61():
    f = Fig(1000, 540); H(f, '창으로 묻는 일은 가운데 하나뿐이다')
    f.box(330, 74, 340, 76, '에이전트가 하려는 일', None, size=19)
    cols = [(40, '묻지 않고 통과', '팀 안에서 되돌릴 수 있다', ['사본에서 고치기', '테스트 실행', '자료 읽기'], SS, S),
            (355, '사람에게 묻기', '팀 밖에 닿거나 되돌리기 번거롭다', ['본래 코드에 합치기', '바깥 서비스 접속', '안내 문구 게시'], AS, A),
            (670, '묻지 않고 차단', '되돌릴 수 없거나 필요 없다', ['환불 금액 확정', '고객에게 발송', '운영 자료 삭제'], CARD, INK)]
    for x, t, s, items, fill, st in cols:
        cx = x + 145
        f.arrow(f'M{500 + (cx-500)*0.35},152 L{cx},206', accent=(st == A))
        rect(f, x, 212, 290, 240, fill, st, 2.4 if st == A else 1.8, 12)
        f.block(cx, 226, [(t, 20, INK, 700, 270), (s, 15, MUTED, 400, 262)])
        for j, it in enumerate(items): f.text(cx, 344 + j * 34, it, 16.5, INK, 400)
    f.text(500, 496, '양쪽 칸을 채울수록 가운데 창은 줄고, 창 하나를 읽는 힘은 살아난다', 16, INK)
    return f

@fig('7-1', '쉬운 일을 넘긴 뒤 사람에게 남는 일과 연습의 양')
def f71():
    f = Fig(1000, 560); H(f, '쉬운 일이 떠나면 연습도 함께 떠난다')
    for x, t, easy, prac in ((70, '넘기기 전', True, 200), (540, '넘긴 뒤', False, 60)):
        rect(f, x, 76, 390, 400, CARD, LINE, 1.8, 14)
        f.text(x + 195, 106, t, 19, INK, 700)
        f.text(x + 110, 140, '사람이 하는 일', 15.5, MUTED); f.text(x + 285, 140, '몸에 쌓이는 연습', 15.5, MUTED)
        if easy:
            rect(f, x + 40, 240, 140, 180, SS, S, 1.8, 8); f.text(x + 110, 330, '쉬운 일', 17, INK, 700)
        else:
            f.add(f'<rect x="{x+40}" y="240" width="140" height="180" rx="8" fill="none" stroke="{MUTED}" stroke-width="1.8" stroke-dasharray="6 5"/>')
            f.text(x + 110, 330, '에이전트에게', 16, MUTED)
        rect(f, x + 40, 170, 140, 62, AS, A, 2.4, 8); f.text(x + 110, 201, '어려운 일', 17, INK, 700)
        rect(f, x + 230, 420 - prac, 110, prac, S, S, 1.5, 6)
        f.line(x + 24, 422, x + 366, 422, INK, 2)
        f.text(x + 285, 446, '많음' if easy else '적음', 16, INK, 700)
        f.text(x + 110, 446, '둘 다' if easy else '어려운 일만', 16, INK, 700)
    f.arrow('M464,276 L534,276', accent=True)
    f.text(500, 520, '크기는 설명을 위한 것이며 측정값이 아니다', 14.5, MUTED)
    return f

@fig('8-1', '같은 일을 맡겨도 연습이 남는 길과 남지 않는 길')
def f81():
    f = Fig(1000, 540); H(f, '갈리는 곳은 맡기기 직전과 받은 직후다')
    for y, t, a, b, r, acc in ((90, '일만 끝나는 길', '바로 맡긴다', '통과했는지만 본다', '끝난 일', False),
                               (300, '연습이 남는 길', '가설을 한 줄 적는다', '가설과 맞춰 본다', '끝난 일과 볼 곳 하나', True)):
        f.text(40, y + 4, t, 17, A if acc else INK, 700, anchor='start')
        y += 30
        f.box(40, y, 200, 110, a, None, accent=acc, size=17)
        f.box(290, y, 180, 110, '에이전트가 일한다', None, soft=SS, size=17)
        f.box(520, y, 200, 110, b, None, accent=acc, size=17)
        f.box(770, y, 190, 110, r, None, size=17)
        for x0, x1 in ((242, 286), (472, 516), (722, 766)): f.arrow(f'M{x0},{y+55} L{x1},{y+55}', accent=acc)
    f.text(500, 492, '가운데 칸은 똑같다. 늘어나는 것은 앞뒤의 짧은 한 줄이다', 16, INK)
    return f

@fig('9-1', '돈과 권한과 기량의 한도가 공유하는 네 가지 뼈대')
def f91():
    f = Fig(1000, 560); H(f, '단위는 달라도 채울 칸은 같다')
    cols = ['쓰기 전에 정한 선', '쓰는 쪽 바깥의 자리', '닿으면 벌어지는 일', '다시 볼 날']
    rows = [('돈', ['하루와 한 달의 금액', '키와 통로', '새 호출을 거절', '값이 바뀌는 날'], SS, S),
            ('권한', ['통과, 묻기, 차단', '도구를 부르기 직전', '사람에게 묻거나 막음', '한 달치 기록을 볼 때'], AS, A),
            ('기량', ['손으로 할 사람의 수', '팀의 일정표', '맡기기를 멈추고 연습', '석 달 뒤'], CARD, INK)]
    for i, c in enumerate(cols): f.text(258 + i * 205, 92, c, 16, INK, 700, max_w=190)
    for r, (n, cs, fill, st) in enumerate(rows):
        y = 124 + r * 128
        rect(f, 30, y, 110, 108, fill, st, 2.2, 12); f.text(85, y + 54, n, 21, INK, 700)
        for i, c in enumerate(cs):
            rect(f, 160 + i * 205, y, 195, 108, CARD, LINE, 1.8, 10); f.text(257 + i * 205, y + 54, c, 16, INK, 400, max_w=172)
    f.text(500, 528, '돈과 권한의 선은 위로 넘지 않게, 기량의 선은 아래로 내려가지 않게 긋는다', 16, INK)
    return f

if __name__ == '__main__':
    for k, (t, fn) in FIGS.items():
        (OUT / f'fig-{k}.svg').write_text(fn().svg(t), encoding='utf-8')
    print(len(FIGS))
