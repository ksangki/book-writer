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
def band(f, x, y, w, h, c, rx=6): f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}"/>')

@fig('1-1', '답을 만든 시간과 확인에 걸리는 시간')
def a():
    f = Fig(1000, 440); H(f, '답을 만든 시간과 확인에 걸리는 시간')
    band(f, 660, 74, 22, 16, A, 3); f.text(690, 83, '답을 만든 시간', 14.5, INK, anchor='start')
    band(f, 820, 74, 22, 16, SS, 3); f.text(850, 83, '확인', 14.5, INK, anchor='start')
    f.text(50, 130, '수학 난제 (나비에-스토크스)', 17, INK, 700, anchor='start')
    band(f, 50, 154, 40, 40, A); band(f, 92, 154, 768, 40, SS)
    f.arrow('M862,174 L950,174', dash=True)
    f.text(50, 216, '답 88시간', 15, A, 700, anchor='start')
    for x, t, s in [(200, '9월 8일', '발표'), (420, '9월 11일', '"서두르지 않는다"')]:
        f.line(x, 154, x, 200, S, 2); f.text(x, 216, t, 15, INK, 700); f.text(x, 238, s, 14, MUTED)
    f.text(870, 216, '끝나는 날은 정해지지 않음', 15, S, 700)
    f.line(50, 268, 950, 268, dash=True)
    f.text(50, 300, '한 개발자의 작은 일', 17, INK, 700, anchor='start')
    band(f, 50, 324, 10, 40, A); band(f, 62, 324, 798, 40, SS)
    f.text(50, 386, '만들기 5분', 15, A, 700, anchor='start'); f.text(860, 386, '검토해서 내보내기까지 이틀', 15, S, 700, anchor='end')
    f.text(500, 420, '띠의 길이는 순서와 많고 적음만 나타내며, 실제 비율은 아니다.', 14, MUTED)
    return f

@fig('2-1', '말한 확률과 실제로 맞은 비율')
def b():
    f = Fig(1000, 560); H(f, '말한 확률과 실제로 맞은 비율')
    X = lambda p: 290 + p*4.4; Y = lambda p: 490 - p*4.1
    f.add(f'<path d="M{X(0)},{Y(0)} L{X(100)},{Y(100)} L{X(100)},{Y(0)} z" fill="{SS}" opacity="0.55"/>')
    f.add(f'<path d="M{X(0)},{Y(0)} L{X(100)},{Y(100)} L{X(0)},{Y(100)} z" fill="{AS}" opacity="0.55"/>')
    f.line(X(0), Y(0), X(100), Y(0), INK, 2); f.line(X(0), Y(0), X(0), Y(100), INK, 2)
    f.line(X(0), Y(0), X(100), Y(100), INK, 2, dash=True)
    for p in (0, 50, 100):
        f.text(X(p), 508, f'{p}%', 14, MUTED); f.text(X(0)-28, Y(p), f'{p}%', 14, MUTED)
    f.text(510, 535, '모델이 말한 확률', 16, INK, 700)
    f.text(150, 285, '실제로 맞은 비율', 16, INK, 700)
    f.text(X(24), Y(90), '선 위: 말이 움츠러듦', 16, A, 700)
    f.text(X(76), Y(12), '선 아래: 큰소리', 16, S, 700)
    f.dot(X(83), Y(87), 9, True); f.arrow(f'M755,{Y(80)} L{X(83)+13},{Y(86)}'); 
    f.text(765, Y(80)-10, '세 자리 곱셈', 15, INK, 700, anchor='start'); f.text(765, Y(80)+12, '말 83% / 실제 87%', 14.5, MUTED, anchor='start')
    f.dot(X(35), Y(56), 9, True); f.text(X(35)+2, Y(56)-40, '나머지 구하는 거듭제곱', 15, INK, 700); f.text(X(35)+2, Y(56)-20, '말 35% / 실제 56%', 14.5, MUTED)
    f.dot(X(30), Y(32), 9, True); f.arrow(f'M{X(45)},{Y(27)} L{X(30)+13},{Y(31.3)}')
    f.text(X(46), Y(27)-8, '두 단계 문장제', 15, INK, 700, anchor='start'); f.text(X(46), Y(27)+13, '말 30% / 실제 32%', 14.5, MUTED, anchor='start')
    return f

@fig('3-1', '같은 도구에 1,000건씩 넣었을 때 표시된 것')
def c():
    f = Fig(1000, 470); H(f, '같은 도구에 1,000건씩 넣었을 때 표시된 것')
    def g(x0, head, tot, real, sub):
        f.text(x0+200, 88, head, 18, INK, 700); f.text(x0+200, 114, sub, 15, MUTED)
        for i in range(tot):
            c, r = i % 20, i // 20
            band(f, x0+c*20, 140+r*13.5, 17, 10.5, A if i < real else SS, 2)
    g(60, '문제가 3%일 때', 121, 24, '표시 121건 가운데 진짜 24건')
    g(540, '문제가 40%일 때', 380, 320, '표시 380건 가운데 진짜 320건')
    f.line(500, 80, 500, 410, dash=True)
    band(f, 330, 432, 17, 12, A, 2); f.text(355, 439, '맞게 짚음', 15, INK, anchor='start')
    band(f, 490, 432, 17, 12, SS, 2); f.text(515, 439, '헛짚음 (한 칸이 한 건)', 15, INK, anchor='start')
    return f

@fig('4-1', '결론이 나가기 전에 지나는 두 개의 문')
def d():
    f = Fig(1000, 390); H(f, '결론이 나가기 전에 지나는 두 개의 문')
    f.box(30, 120, 130, 84, '들어온 일', size=16)
    f.box(235, 108, 210, 108, '재료가 있는가', '프로그램이 확인', accent=True)
    f.box(530, 108, 210, 108, '직접 증거가 있는가', '결론을 받기 전에 확인', accent=True)
    f.box(825, 120, 145, 84, '원인', '증거와 함께', size=18)
    f.arrow('M162,162 L231,162'); f.arrow('M447,162 L526,162'); f.arrow('M742,162 L821,162')
    f.text(486, 144, '있음', 14.5, MUTED); f.text(781, 144, '있음', 14.5, MUTED)
    f.arrow('M340,218 L340,282', dash=True); f.arrow('M635,218 L635,282', dash=True)
    f.text(375, 250, '없음', 14.5, S, 700); f.text(690, 250, '모자람', 14.5, S, 700)
    f.box(220, 286, 240, 78, '중단 안내', '무엇이 없는지 적는다', soft=SS)
    f.box(505, 286, 260, 78, '원인 미특정', '유력한 방향과 구할 기록', soft=SS)
    return f

@fig('5-1', '확인의 네 계단')
def e():
    f = Fig(1000, 500); H(f, '확인의 네 계단')
    for i, (l, s, hot) in enumerate([('단계가 이어진다', '기계가 검사한다', 0), ('물음에 들어맞는다', '처음 물음과 대조한다', 0), ('왜 그런지 안다', '사람이 이해한다', 1), ('함께 받아들인다', '공동체가 받아들인다', 1)]):
        x, y = 50+225*i, 350-80*i
        f.box(x, y, 225, 430-y, '', soft=AS if hot else SS, rx=4)
        f.text(x+112, y+32, l, 17, INK, 700); f.text(x+112, y+57, s, 14.5, MUTED)
    f.line(500, 440, 500, 482, dash=True)
    f.text(275, 462, '도구가 거들 수 있는 두 계단', 15.5, S, 700); f.text(725, 462, '사람이 시간을 들여야 오르는 두 계단', 15.5, A, 700)
    return f

@fig('6-1', '물음에서 답으로 가는 두 길')
def g():
    f = Fig(1000, 490); H(f, '물음에서 답으로 가는 두 길')
    f.box(40, 190, 130, 84, '물음', size=19); f.box(830, 190, 130, 84, '답', size=19)
    f.arrow('M172,216 L826,216'); f.text(500, 148, '곧은 길: 답을 산다', 17, S, 700); f.text(500, 176, '답만 남는다', 14.5, MUTED)
    import math
    W = lambda x: 352 + 34*math.sin((x-140)/360*2*math.pi)
    pts = ' '.join(f'L{x},{W(x):.1f}' for x in range(150, 861, 10))
    f.arrow(f'M105,276 C108,320 120,345 150,{W(150):.1f} {pts} C885,{W(860)-2:.1f} 893,330 893,278', accent=True)
    f.text(500, 272, '굽은 길: 과정을 산다', 17, A, 700)
    for x, t in [(230, '버린 후보'), (590, '어디서 막혔는지'), (770, '설명할 수 있는 사람')]:
        f.dot(x, W(x), 8); f.text(x, W(x)+(-24 if x == 770 else 30), t, 15.5, INK, 700)
    f.arrow('M930,278 L930,450 L75,450 L75,280', dash=True)
    f.text(500, 470, '답이 먼저 나와도 되돌아와 채울 수 있다', 14.5, MUTED)
    return f

@fig('7-1', '정하고 가는 두 길과 정하지 않은 샛길')
def h():
    f = Fig(1000, 450); H(f, '정하고 가는 두 길과 정하지 않은 샛길')
    f.box(40, 190, 150, 84, 'AI가 쓴 코드', size=17)
    f.arrow('M192,215 C300,120 340,115 716,115', accent=True); f.arrow('M192,250 C300,360 340,365 716,365', accent=True)
    f.text(490, 92, '읽는 길', 17, A, 700); f.text(490, 392, '읽지 않는 길', 17, A, 700)
    f.box(720, 74, 240, 82, '받침이 있다', '설명할 수 있는 사람', accent=True); f.box(720, 324, 240, 82, '받침이 있다', '자세한 명세와 확인 장치', accent=True)
    f.arrow('M395,121 C450,135 440,240 716,240', dash=True)
    f.text(590, 176, '바빠서 훑어보기 시작한 샛길', 15.5, S, 700); f.text(560, 268, '입구에 표지판이 없다', 14.5, MUTED)
    f.box(720, 199, 240, 82, '받침이 없다', '사람도 장치도 없음', soft=SS)
    return f

@fig('8-1', '채점 기준이 오는 두 길')
def i():
    f = Fig(1000, 500); H(f, '채점 기준이 오는 두 길')
    f.text(40, 84, '답을 보고 기준을 만들 때', 17, S, 700, anchor='start')
    f.box(60, 118, 170, 78, '물음'); f.box(400, 118, 170, 78, '답'); f.box(740, 118, 170, 78, '기준', soft=SS)
    f.arrow('M232,157 L396,157'); f.arrow('M572,142 L736,142'); f.text(654, 122, '답을 보고 적는다', 14.5, MUTED)
    f.arrow('M736,174 L574,174', dash=True); f.text(654, 197, '그 기준으로 채점', 14.5, MUTED)
    f.text(485, 226, '틀린 답도 통과하기 쉽다', 16, S, 700)
    f.line(40, 258, 960, 258, dash=True)
    f.text(40, 290, '답과 기준이 따로 나올 때', 17, A, 700, anchor='start')
    f.box(60, 350, 170, 78, '물음'); f.box(400, 304, 170, 70, '답'); f.box(400, 404, 170, 70, '기준', '답을 보지 않은 쪽', accent=True)
    f.arrow('M232,378 L396,342'); f.arrow('M232,400 L396,436', accent=True)
    f.box(740, 345, 220, 90, '둘이 만난다', '어긋나면 틀림이 드러난다', accent=True)
    f.arrow('M572,340 L736,374'); f.arrow('M572,438 L736,405', accent=True)
    return f

@fig('9-1', '맡긴 뒤에 도는 두 고리')
def j():
    f = Fig(1000, 480); H(f, '맡긴 뒤에 도는 두 고리')
    def ring(x, head, L4, acc, soft):
        f.text(x+225, 84, head, 17, A if acc else S, 700)
        P = [(x, 120), (x+250, 120), (x+250, 340), (x, 340)]
        for (px, py), (l, s) in zip(P, L4): f.box(px, py, 200, 90, l, s or None, accent=acc, soft=soft, size=16)
        for d in [f'M{x+202},165 L{x+246},165', f'M{x+350},212 L{x+350},336', f'M{x+248},385 L{x+204},385', f'M{x+100},338 L{x+100},214']: f.arrow(d, accent=acc)
    ring(30, '줄어드는 고리', [('맡긴다', ''), ('직접 하지 않는다', ''), ('알아보는 힘이 준다', ''), ('의심하지 못한다', '그래서 더 맡긴다')], False, SS)
    ring(520, '지키는 고리', [('맡긴다', ''), ('일부를 먼저 풀어 본다', ''), ('어긋난 까닭을 찾는다', ''), ('맡길 범위를 고친다', '')], True, None)
    f.line(500, 80, 500, 440, dash=True)
    return f

if __name__ == '__main__':
    for k, (t, fn) in FIGS.items():
        (OUT / f'fig-{k}.svg').write_text(fn().svg(t), encoding='utf-8')
    print(len(FIGS))
