/* 발표 영상: 슬라이드 넘김 모션 (talk_video.py가 window.PLAN을 이 파일 앞에 붙여 reel/scenes.js로 쓴다).
 * 원칙: 글자가 읽혀야 한다. 머무는 동안은 1.2% 이하의 느린 당김만, 움직임은 넘길 때에 모은다.
 * 같은 장 안(push): 오른쪽에서 140px 밀려 들어오고 앞 슬라이드는 왼쪽으로 비키며 어두워진다
 * 장이 바뀔 때(chapter): 강조색 세로선이 왼쪽에서 오른쪽으로 닦는다
 * 부 구분(part): 바탕색에서 떠오르며 3.5% 확대에서 가라앉는다 / 처음은 페이드, 끝은 바탕색으로 닫는다 */
const { ease, prog, clamp, lerp, css, h } = REEL;
const P = window.PLAN, SEG = P.segs, FPS = 30, HALF = 0.5 / FPS;
const ACC = P.theme.accent, BG = P.theme.bg;
REEL.config({ duration: P.total, fps: FPS, width: 1920, height: 1080 });

function rgba(hex, a) {
  const n = parseInt(hex.slice(1), 16);
  return `rgba(${n >> 16},${(n >> 8) & 255},${n & 255},${a})`;
}

SEG.forEach((g, i) => {
  const next = SEG[i + 1];
  const outT = next ? next.tin : 0;
  const start = g.start - HALF, end = g.start + g.dur + outT - HALF;
  REEL.scene({
    id: 'g' + i, start, end,
    setup(el) {
      css(el, { background: BG });
      this.wrap = h('div', 'full', el); css(this.wrap, { transformOrigin: '50% 50%', willChange: 'transform' });
      const im = REEL.img('../assets/slides/' + g.img); this.wrap.appendChild(im);
      css(im, { position: 'absolute', left: 0, top: 0, width: '1920px', height: '1080px' });
      this.shade = h('div', 'full', el); css(this.shade, { background: BG, opacity: 0 });
      if (g.kind === 'chapter') {
        this.bar = h('div', 'a', el);
        css(this.bar, { top: 0, width: '6px', height: '1080px', background: ACC, boxShadow: `0 0 28px 6px ${rgba(ACC, 0.55)}`, opacity: 0 });
      }
    },
    render(lt) {
      const tin = g.tin, inP = prog(lt, 0, tin, ease.outCubic);
      const hold = clamp(lt / (g.dur + outT));
      const sc = g.kind === 'part' ? lerp(1.035, 1.0, ease.outCubic(clamp(lt / tin))) : 1 + 0.012 * hold;
      let x = 0, op = 1, clip = 'none';
      if (g.kind === 'push') { x = (1 - inP) * 140; op = clamp(lt / (tin * 0.6)); }
      else if (g.kind === 'chapter') {
        const w = prog(lt, 0, tin, ease.inOutCubic);
        clip = `inset(0 ${((1 - w) * 100).toFixed(3)}% 0 0)`;
        this.bar.style.left = (w * 1920 - 3).toFixed(1) + 'px';
        this.bar.style.opacity = lt < tin ? (w < 0.97 ? 1 : (1 - w) / 0.03) : 0;
      }
      else { op = prog(lt, 0, tin, ease.inOutSine); }   // first · part · fromPart
      let shade = 0;
      if (next && lt > g.dur) {
        const o = prog(lt, g.dur, outT, ease.inOutCubic);
        if (next.kind === 'push') { x -= o * 70; shade = o * 0.55; }
        else if (next.kind === 'chapter') { shade = o * 0.35; }
        else { shade = o * 0.9; }
      }
      if (!next) shade = prog(lt, g.dur - 1.4, 1.2, ease.inOutSine);
      this.wrap.style.transform = `translateX(${x.toFixed(2)}px) scale(${sc.toFixed(5)})`;
      this.wrap.style.opacity = op.toFixed(4);
      this.wrap.style.clipPath = clip;
      this.shade.style.opacity = shade.toFixed(4);
    }
  });
});
