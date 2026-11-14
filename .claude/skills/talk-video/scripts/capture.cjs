// 발표자료(deck.py 산출 index.html)의 슬라이드를 1920×1080 PNG로 찍는다.
// 사용법: node capture.cjs <presentation/index.html> <출력 폴더> "<표지 라벨>" <슬라이드 번호...>
// - 1440×810 뷰포트에 deviceScaleFactor 4/3로 찍는다(1920 폭에서 찍으면 데스크톱 레이아웃이 깨진다).
// - 슬라이드 하나만 보이게 하는 style은 한 요소를 계속 고쳐 쓴다(addStyleTag를 쌓으면 첫 슬라이드만 찍힌다).
// - 표지·끝장의 "1시간 발표"는 영상 길이에 맞는 라벨로 바꾼다. 쪽 번호는 숨긴다.
const path = require('path');
const os = require('os');
const { chromium } = require(path.join(os.homedir(), '.claude/skills/showreel/scripts/node_modules/playwright-core'));
const [html, outdir, label, ...nums] = process.argv.slice(2);
const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
(async () => {
  const b = await chromium.launch({ executablePath: CHROME });
  const p = await b.newPage({ viewport: { width: 1440, height: 810 }, deviceScaleFactor: 4 / 3 });
  await p.goto('file://' + path.resolve(html));
  await p.evaluate(async () => {
    await document.fonts.ready;
    await Promise.all([...document.images].map(i => i.decode().catch(() => {})));
  });
  await p.evaluate(lab => {
    const st = document.createElement('style'); st.id = 'capstyle'; document.head.appendChild(st);
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let n; (n = w.nextNode());) if (n.textContent.includes('1시간 발표')) n.textContent = n.textContent.replace('1시간 발표', lab);
  }, label);
  for (const n of nums.map(Number)) {
    await p.evaluate(n => {
      document.getElementById('capstyle').textContent =
        `.page-num,.progress,.nav,.controls{visibility:hidden!important}.slide{display:none!important}#s${n}{display:flex!important}`;
    }, n);
    await p.waitForTimeout(250);
    await p.screenshot({ path: path.join(outdir, `s${String(n).padStart(2, '0')}.png`) });
  }
  await b.close();
})();
