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
def band(f, x, y, w, h, c): f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/>')

def run(speed=1, maint=1, start=None, months=61, a=10, b=5):
    """1장의 셈: 한 달 20일, 코드 1개월분당 첫해 10일, 이후 해마다 5일."""
    out, r = [], []
    for m in range(months):
        on = start is None or m >= start
        s, k = (speed, maint) if on else (1, 1)
        d = sum(o*kk*((a if m-j <= 12 else b)/12) for j, (o, kk) in enumerate(out))
        cap = max(0, 1-d/20); out.append((cap*s, k)); r.append(cap*s*100)
    return r

@fig('1-1', '도구를 들인 뒤 새 코드 산출의 변화')
def a():
    f = Fig(1000, 500); H(f, '도구를 들인 뒤 새 코드 산출의 변화')
    X = lambda m: 90 + m*17.5; Y = lambda v: 420 - v*3.1
    for v in (0, 25, 50, 75, 100):
        f.line(90, Y(v), 720, Y(v)); f.text(78, Y(v), str(v), 14, MUTED, anchor='end')
    for m, l in ((0, '들인 달'), (6, '6개월'), (12, '1년'), (24, '2년'), (36, '3년')): f.text(X(m), 446, l, 14.5, MUTED)
    f.text(90, 82, '새 코드 산출(유지보수가 없는 첫 달 = 100)', 14, MUTED, anchor='start')
    rows = [(dict(), '도구 없이', MUTED, 2.5, '7 6', 0), (dict(speed=2, maint=2), '2배, 유지비도 2배', S, 3.5, '', 0),
            (dict(speed=2, maint=1), '2배, 유지비 그대로', INK, 3, '', 0), (dict(speed=2, maint=.5), '2배, 유지비 절반', A, 4, '', 0)]
    for kw, l, c, w, dash, _ in rows:
        r = run(start=24, **kw)[24:61]
        p = ' '.join(f'{"M" if i == 0 else "L"}{X(i):.1f},{Y(v):.1f}' for i, v in enumerate(r))
        f.add(f'<path d="{p}" fill="none" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
        dy = {'도구 없이': 6, '2배, 유지비 그대로': -6}.get(l, 0)
        f.text(732, Y(r[-1])+dy, l, 16, c, 700, anchor='start')
    f.text(500, 480, '이 책의 계산. 2년 된 팀을 가정한 값이며 실제 팀을 측정한 결과가 아니다.', 14, MUTED)
    return f

@fig('2-1', '갈래별로 들어온 문제와 사라진 문제')
def b():
    f = Fig(1000, 430); H(f, '갈래별로 들어온 문제와 사라진 문제')
    D = [('코드 냄새', 432748, 439817), ('정확성 문제', 28931, 25189), ('보안 문제', 22687, 15345)]
    for i, (l, n, g) in enumerate(D):
        y = 105 + i*92; r = g/n
        f.text(200, y+24, l, 18, INK, 700, anchor='end')
        W = 430
        band(f, 225, y, W, 22, SS); band(f, 225, y+27, W*r, 22, A)
        f.text(225+W+14 if r <= 1 else 225+W*r+14, y+11, f'들어옴 {n:,}', 15, S, 700, anchor='start')
        f.text(225+max(W, W*r)+14, y+38, f'사라짐 {g:,}', 15, A, 700, anchor='start')
        f.text(900, y+24, f'{r:.0%}', 22, INK, 700)
    f.text(900, 80, '들어온 수 대비', 14, MUTED)
    f.text(500, 388, '갈래마다 들어온 수를 같은 길이로 맞춰 그렸다. 갈래끼리 막대 길이를 견주지 않는다.', 14, MUTED)
    return f

@fig('3-1', '같은 질문을 옛 코드와 새 코드에 던지는 순환')
def c():
    f = Fig(1000, 460); H(f, '같은 질문을 옛 코드와 새 코드에 던지는 순환')
    f.box(40, 185, 210, 100, '바깥에서 묻는 테스트', '속이 바뀌어도 그대로', accent=True)
    f.box(340, 90, 190, 80, '옛 코드', '지금까지의 답'); f.box(340, 300, 190, 80, '새 코드', '옮긴 뒤의 답')
    f.box(620, 185, 160, 100, '답이 같은가', None)
    f.box(845, 185, 125, 100, '다음 부분', '하나씩 넘어간다', soft=AS)
    f.arrow('M252,215 L336,140'); f.arrow('M252,255 L336,330'); f.arrow('M532,140 L616,212'); f.arrow('M532,330 L616,258')
    f.arrow('M782,235 L841,235', accent=True, label='같다', lx=810, ly=216)
    f.arrow('M700,287 L700,415 L435,415 L435,384', dash=True); f.text(570, 398, '다르면 새 코드를 고친다', 15, S, 700)
    return f

@fig('4-1', '네 개의 창에서 보이는 것')
def d():
    f = Fig(1000, 440); H(f, '네 개의 창에서 보이는 것')
    D = [('테스트', '오늘의 쓰임', '적어 둔 동작이 맞는가'), ('검사 도구', '아직 터지지 않은 위험', '메모리를 잘못 쓰는 길이 있는가'), ('사람의 읽기', '이름과 속의 어긋남', '안전하다는 이름이 참인가'), ('실제 사용', '상상하지 못한 입력', '바깥세상에서 버티는가')]
    for i, (l, s, q) in enumerate(D):
        x = 35 + i*238
        f.add(f'<rect x="{x}" y="85" width="216" height="215" rx="12" fill="{CARD}" stroke="{A}" stroke-width="2.5"/>')
        f.line(x+108, 145, x+108, 85, A, 2); f.line(x, 145, x+216, 145, A, 2)
        band(f, x+38, 98, 140, 34, AS); f.text(x+108, 115, l, 18, INK, 700)
        f.text(x+108, 192, s, 18, A, 700, max_w=180); f.text(x+108, 255, q, 15, MUTED, max_w=180)
    band(f, 35, 330, 930, 60, SS)
    f.text(500, 360, '네 창 어디에도 보이지 않는 자리는 남는다. 모르는 것으로 적어 둔다.', 17, S, 700)
    return f

@fig('5-1', '조각씩 가는 길과 한꺼번에 가는 길')
def e():
    f = Fig(1000, 420); H(f, '조각씩 가는 길과 한꺼번에 가는 길')
    f.text(40, 135, '조각씩', 18, A, 700, anchor='start'); f.text(40, 265, '한꺼번에', 18, S, 700, anchor='start')
    for i in range(5):
        x = 150 + i*88; band(f, x, 108, 78, 26, LINE); band(f, x, 108, 78*(i+1)/5, 26, A)
        f.text(x+39, 154, f'{i+1}조각', 14, MUTED)
    band(f, 150, 238, 250, 26, LINE); band(f, 410, 238, 168, 26, S)
    f.text(275, 284, '옛 코드는 그대로 둔다', 14, MUTED); f.text(494, 284, '하루에 바꿔 낀다', 14, MUTED)
    f.text(365, 82, '옛 코드와 새 코드가 함께 돈다', 14.5, INK)
    for y in (121, 251): f.arrow(f'M592,{y} L646,{y}')
    band(f, 655, 70, 305, 235, AS); f.text(807, 150, '옮긴 뒤 떠안는 구간', 19, INK, 700)
    f.text(807, 205, '고치고, 갈아 끼우고, 답하고, 언젠가 지운다', 15, MUTED, max_w=250)
    f.text(500, 365, '왼쪽 길이는 순서를 보이려는 것이며 실제 기간의 비율이 아니다.', 14, MUTED)
    return f

@fig('6-1', '고침이 톱니로 바뀌는 순서')
def g():
    f = Fig(1000, 450); H(f, '고침이 톱니로 바뀌는 순서')
    pts = 'M60,390 '
    x, y = 60, 390
    for i in range(4): pts += f'L{x+225},{y-62} L{x+225},{y-22} '; x += 225; y -= 22
    f.add(f'<path d="{pts}L960,390 Z" fill="{AS}" stroke="{A}" stroke-width="2.5" stroke-linejoin="round"/>')
    for i, (l, s) in enumerate([('고친다', '문자가 두 번 가는 문제'), ('테스트를 쓴다', '이름에 사연을 담는다'), ('되돌려 본다', '실패해야 잠긴 것이다'), ('다시 고친다', '여기가 새 바닥이다')]):
        f.box(62+i*225, 105, 200, 84, l, s, accent=(i == 2))
        if i < 3: f.arrow(f'M{264+i*225},147 L{284+i*225},147')
    f.text(500, 235, '잠그지 않은 고침은 다음 변경에서 미끄러진다', 16, S, 700)
    f.text(500, 418, '바닥은 한 칸씩 올라간다', 15, MUTED)
    return f

@fig('7-1', '답이 없는 고리와 답이 돌아오는 고리')
def h():
    f = Fig(1000, 450); H(f, '답이 없는 고리와 답이 돌아오는 고리')
    f.text(250, 88, '안내문에 적은 규칙', 18, S, 700); f.text(750, 88, '빌드에 적은 규칙', 18, A, 700)
    f.line(500, 75, 500, 410, LINE, 2)
    f.box(145, 115, 210, 70, '안내문을 읽는다', None, soft=SS); f.box(145, 225, 210, 70, '코드를 쓴다', None)
    f.box(145, 335, 210, 70, '다음 일로 간다', '어긴 줄도 모른다')
    f.arrow('M250,187 L250,221'); f.arrow('M250,297 L250,331')
    f.box(590, 115, 210, 70, '코드를 쓴다', None); f.box(590, 225, 210, 70, '빌드가 확인한다', None, accent=True); f.box(590, 335, 210, 70, '다음 일로 간다', '지킨 것이 확인됐다')
    f.arrow('M695,187 L695,221'); f.arrow('M695,297 L695,331', accent=True)
    f.arrow('M802,260 L890,260 L890,150 L804,150', accent=True)
    f.text(905, 195, '어디가', 14.5, A, 700, anchor='start'); f.text(905, 217, '왜 틀렸나', 14.5, A, 700, anchor='start')
    return f

@fig('8-1', '정보가 놓일 네 자리')
def i():
    f = Fig(1000, 470); H(f, '정보가 놓일 네 자리')
    D = [('저장소 맨 위 안내문', '지도와 되돌릴 수 없는 위험'), ('폴더 안의 짧은 글', '맡는 일, 맡지 않는 일, 확인 명령'), ('코드 옆 한 줄', '왜 이렇게 했는가'), ('이름', '무엇을 하는가')]
    for k, (l, s) in enumerate(D):
        w = 330 + k*110; f.box(440-w/2, 85+k*84, w, 70, l, s, accent=(k == 3), size=18)
    f.arrow('M850,390 L850,95', dash=True)
    f.text(850, 72, '낡아도 모른다', 15, S, 700); f.text(850, 415, '바뀔 때 함께 바뀐다', 15, A, 700)
    f.text(440, 444, '아래에 둘 수 있는 것은 위로 올리지 않는다', 15, MUTED)
    return f

@fig('9-1', '요청에서 결정까지')
def j():
    f = Fig(1000, 470); H(f, '요청에서 결정까지')
    f.box(30, 180, 130, 90, '요청'); f.box(215, 180, 180, 90, '계산서 여섯 줄', '십 분이면 된다')
    f.box(455, 180, 190, 90, '떠안을 이름이 있나', None, accent=True)
    f.box(730, 85, 235, 84, '만든다', '잠글 규칙과 지울 날을 함께', soft=AS)
    f.box(730, 280, 235, 84, '다른 길을 찾는다', '줄이기, 얹기, 두 주 견본', soft=SS)
    f.arrow('M162,225 L211,225'); f.arrow('M397,225 L451,225')
    f.arrow('M647,205 L726,135', accent=True); f.text(672, 150, '있다', 15, A, 700)
    f.arrow('M647,245 L726,315'); f.text(672, 300, '없다', 15, S, 700)
    f.arrow('M845,366 L845,425 L305,425 L305,274', dash=True); f.text(575, 407, '줄인 요청으로 다시 채운다', 14.5, MUTED)
    f.arrow('M967,127 L985,127 L985,60 L95,60 L95,176', dash=True); f.text(480, 78, '지울 조건에 걸리면 지우고 자리를 비운다', 14.5, MUTED)
    return f

if __name__ == '__main__':
    for k, (t, fn) in FIGS.items(): (OUT/f'fig-{k}.svg').write_text(fn().svg(t))
