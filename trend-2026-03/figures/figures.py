import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from figlib import *
import figlib as L
OUT = pathlib.Path(__file__).parent
FIGS = {}
A, AS, S, SS = L.ACCENT, L.ACCENT_SOFT, L.SECOND, L.SECOND_SOFT
INK, MUTED, CARD = L.INK, L.MUTED, L.CARD
def fig(i, t):
    def d(fn): FIGS[i] = (t, fn); return fn
    return d
def H(f, s): f.text(f.w/2, 38, s, 21, INK, 700)
def band(f, x, y, w, h, c): f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/>')

@fig('1-1', '맡길 한 문장이 세 길로 갈린다')
def a():
    f = Fig(1000, 440); H(f, '맡길 한 문장이 세 길로 갈린다')
    f.box(30, 110, 170, 84, '한 문장', '언제, 무엇을, 누구에게')
    f.box(270, 110, 240, 84, '뜻을 헤아려야 하나?', soft=SS)
    f.box(590, 110, 240, 84, '앞 결과에 따라 순서가 바뀌나?', soft=SS)
    f.arrow('M202,152 L266,152'); f.arrow('M512,152 L586,152'); f.text(549, 134, '예', 15, INK, 700)
    f.box(270, 310, 240, 90, '예약 작업과 스크립트', '어디서 멈췄는지 찾기 쉽다')
    f.box(550, 310, 200, 90, '모델 한 번 부르기', '순서는 늘 같다')
    f.box(790, 310, 180, 90, '에이전트', '길을 스스로 고른다', accent=True)
    f.arrow('M390,196 L390,306'); f.text(430, 252, '아니오', 15, INK, 700)
    f.arrow('M650,196 L650,306'); f.text(690, 252, '아니오', 15, INK, 700)
    f.arrow('M832,152 L880,152 L880,306', accent=True); f.text(902, 230, '예', 15, A, 700)
    return f

@fig('2-1', '아침 7시를 지나는 두 시간선')
def b():
    f = Fig(1000, 420); H(f, '아침 7시를 지나는 두 시간선')
    x = lambda h: 190 + h * 32          # 0시 = 전날 저녁 8시
    P = [(0, '오후 8시'), (4, '자정'), (11, '오전 7시'), (13, '오전 9시'), (24, '오후 8시')]
    for h, t in P:
        f.text(x(h), 86, t, 15, A if h == 11 else MUTED, 700 if h == 11 else 400)
    f.line(x(11), 104, x(11), 335, A, 2.5, True)
    f.text(100, 155, '노트북', 18, INK, 700); f.text(100, 275, '작은 서버', 18, INK, 700)
    band(f, x(0), 135, x(3)-x(0), 40, SS); band(f, x(13), 135, x(24)-x(13), 40, SS)
    f.add(f'<rect x="{x(3)}" y="135" width="{x(13)-x(3)}" height="40" rx="8" fill="none" stroke="{MUTED}" stroke-width="1.8" stroke-dasharray="6 5"/>')
    f.text(x(1.5), 155, '깨어 있음', 14, INK); f.text(x(6.5), 155, '덮개를 닫고 잠듦', 15, MUTED); f.text(x(18.5), 155, '깨어 있음', 15, INK)
    f.text(x(11)+12, 200, '지나감: 오류도 기록도 없다', 15, S, 700, anchor='start')
    band(f, x(0), 255, x(24)-x(0), 40, AS); f.text(x(5), 275, '계속 켜져 있음', 15, INK)
    f.dot(x(11), 275, 10, True); f.text(x(11)+12, 320, '실행됨: 시계가 어느 나라 시각인지 확인', 15, A, 700, anchor='start')
    f.text(500, 385, '덮개를 닫은 시간은 설명을 위한 예다.', 14, MUTED)
    return f

@fig('3-1', '손님을 맞는 상자와 열쇠가 있는 상자')
def c():
    f = Fig(1000, 440); H(f, '손님을 맞는 상자와 열쇠가 있는 상자')
    f.box(30, 175, 120, 80, '손님', '누구나')
    f.add(f'<rect x="220" y="90" width="270" height="250" rx="14" fill="{SS}" stroke="{S}" stroke-width="2"/>')
    f.text(355, 118, '바깥 상자', 18, S, 700)
    f.box(245, 145, 220, 76, '손님을 맞는 에이전트', '읽기 전용 명령만', size=16)
    f.box(245, 240, 220, 76, '공개 저장소, 소개 자료', '잃어도 되는 것', size=16)
    f.add(f'<rect x="710" y="90" width="260" height="250" rx="14" fill="{AS}" stroke="{A}" stroke-width="2"/>')
    f.text(840, 118, '안쪽 상자', 18, A, 700)
    f.box(735, 145, 210, 76, '주인의 에이전트', '사설망 안에만', size=16)
    f.box(735, 240, 210, 76, '메일, 일정, 개인 맥락', '지켜야 하는 것', size=16)
    f.arrow('M152,205 L216,205')
    f.arrow('M492,180 L706,180', accent=True); f.text(600, 136, '지나는 요청 세 가지', 15, A, 700); f.text(600, 160, '일정, 가능 시간, 연락처', 14, MUTED)
    f.arrow('M492,280 L590,280', dash=True); f.text(610, 280, '×', 30, S, 700); f.text(600, 312, '"이것도 시켜 줘"', 14.5, MUTED)
    f.text(500, 392, '통로가 남아 있는 만큼 위험도 남는다. 통로의 규칙은 바깥 에이전트의 판단에 기대지 않는 편이 낫다.', 15, INK)
    return f

@fig('4-1', '안쪽에 적은 멈춤과 바깥에 건 멈춤')
def d():
    f = Fig(1000, 500); H(f, '안쪽에 적은 멈춤과 바깥에 건 멈춤')
    f.add(f'<rect x="60" y="80" width="880" height="380" rx="24" fill="{AS}" stroke="{A}" stroke-width="2.5"/>')
    f.text(500, 110, '바깥: 에이전트가 읽지 않아도 작동한다', 17, A, 700)
    f.add(f'<rect x="330" y="195" width="340" height="160" rx="18" fill="{CARD}" stroke="{MUTED}" stroke-width="2" stroke-dasharray="6 5"/>')
    f.text(500, 222, '안쪽: 읽고 따라야 힘이 있다', 16, INK, 700)
    f.box(348, 248, 148, 84, '대화 속 지시', '빠질 수 있다', size=15, soft=SS)
    f.box(504, 248, 148, 84, '"멈춰" 메시지', '줄 맨 뒤에 선다', size=15, soft=SS)
    for x, y, l, s in [(90, 145, '실행 횟수', '예약 설정'), (90, 245, '읽고 보내는 양', '코드'), (90, 345, '지출 상한', '모델 공급사 화면'), (700, 145, '끊는 열쇠', '휴대전화에서'), (700, 245, '안 옴 알림', '다른 서비스'), (700, 345, '도착 확인', '받는 쪽에서')]:
        f.box(x, y, 210, 78, l, s, size=17)
    f.text(500, 425, '혼자 운영한다면 바깥부터 채운다', 15, MUTED)
    return f

@fig('5-1', '판단은 늘어도 확인하는 사람은 하나다')
def e():
    f = Fig(1000, 500); H(f, '판단은 늘어도 확인하는 사람은 하나다')
    rows = [(75, 120, 850, 60, '시장과 업종을 보는 모델 여럿', CARD), (185, 210, 630, 60, '기업과 위험을 보는 모델 여럿', CARD), (320, 300, 360, 60, '최종 결정을 내리는 모델 하나', SS)]
    for x, y, w, h, l, c in rows: f.box(x, y, w, h, l, soft=c)
    f.arrow('M500,182 L500,206'); f.arrow('M500,272 L500,296'); f.arrow('M500,362 L500,396', accent=True)
    f.box(390, 400, 220, 72, '확인하는 사람 한 명', accent=True)
    f.text(180, 420, '위쪽 칸은 늘릴 수 있다', 15, MUTED); f.text(180, 446, '읽을 글도 함께 늘어난다', 15, MUTED)
    f.text(810, 420, '사람의 하루는 늘지 않는다', 15, A, 700)
    return f

if __name__ == '__main__':
    for i, (t, fn) in FIGS.items():
        (OUT/f'fig-{i}.svg').write_text(fn().svg(t), encoding='utf-8')
    print(len(FIGS))
