// Builds RAG-architectures-playbook.pptx. Run from the repo root: node src/deck/build.js
const pptxgen = require('pptxgenjs'), JSZip = require('jszip'), fs = require('fs');
const OUT = 'RAG-architectures-playbook.pptx';
const THEME = { name: 'RAG architectures playbook', dk1: '141A26', lt1: 'FFFFFF', dk2: '566072', lt2: 'F2F4F8',
  accent1: '3D348B', accent2: 'E8590C', accent3: '2F3A4F', accent4: 'A3ADBD', accent5: 'ECEAFA', accent6: 'FDEADF', hlink: '3D348B', folHlink: '566072' };
const p = new pptxgen(); p.layout = 'LAYOUT_WIDE'; p.title = 'The RAG architectures playbook'; p.author = 'Seyhun Akyürek'; p.company = ''; p.theme = { headFontFace: 'Arial', bodyFontFace: 'Arial' };
const C = p.SchemeColor, INK = C.text1, MUT = C.text2, BG = C.background1, SOFT = C.background2;
const AG = C.accent1, HU = C.accent2, SL = C.accent3, GR = C.accent4, AGS = C.accent5, HUS = C.accent6, S = p.shapes;

p.defineSlideMaster({ title: 'Cover', background: { color: AG }, objects: [
  { placeholder: { options: { name: 'title', type: 'title', x: .7, y: 1.5, w: 6.3, h: 2.6, fontSize: 48, bold: true, color: BG, align: 'left', valign: 'bottom', margin: 0 }, text: '' } },
  { placeholder: { options: { name: 'body', type: 'body', x: .7, y: 4.4, w: 5.4, h: 1.2, fontSize: 20, color: BG, align: 'left', valign: 'top', margin: 0 }, text: '' } }] });
p.defineSlideMaster({ title: 'Content', background: { color: BG }, slideNumber: { x: 12.13, y: 6.98, w: .6, h: .3, fontSize: 11, color: MUT, align: 'right' }, objects: [
  { placeholder: { options: { name: 'title', type: 'title', x: .6, y: .45, w: 12.13, h: 1, fontSize: 30, bold: true, color: INK, align: 'left', valign: 'top', margin: 0 }, text: '' } },
  { text: { text: 'The RAG architectures playbook', options: { x: .6, y: 6.98, w: 5, h: .3, fontSize: 11, color: MUT, margin: 0 } } }] });
p.defineSlideMaster({ title: 'Closing', background: { color: AG }, objects: [
  { placeholder: { options: { name: 'title', type: 'title', x: .7, y: .7, w: 11.9, h: 1.1, fontSize: 36, bold: true, color: BG, align: 'left', valign: 'top', margin: 0 }, text: '' } }] });

let sec = ''; const section = t => { sec = t; p.addSection({ title: t }); };
const slide = (title, notes, m = 'Content') => { const s = p.addSlide({ masterName: m, sectionTitle: sec }); s.addText(title, { placeholder: 'title' }); s.addNotes(notes); return s; };
const T = (s, t, x, y, w, h, o = {}) => s.addText(t, { isTextBox: true, x, y, w, h, fontSize: 16, color: INK, margin: 0, valign: 'top', align: 'left', ...o });
const box = (s, t, x, y, w, h, fill, line, o = {}) => s.addText(t, { shape: S.ROUNDED_RECTANGLE, rectRadius: .06, x, y, w, h, fill: { color: fill }, line: { color: line, width: 1.25 }, fontSize: 13, color: INK, align: 'center', valign: 'middle', margin: 4, ...o });
const seg = (s, x1, y1, x2, y2, arrow = true, color = MUT) => { // straight connector with the arrow at (x2, y2)
  const back = x2 < x1 || y2 < y1;
  s.addShape(S.LINE, { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1), h: Math.abs(y2 - y1), line: { color, width: 1.5, ...(arrow ? (back ? { beginArrowType: 'triangle' } : { endArrowType: 'triangle' }) : {}) } }); };
const gate = (s, t, cx, cy, r = .27) => { s.addShape(S.DIAMOND, { x: cx - r, y: cy - r, w: 2 * r, h: 2 * r, fill: { color: HU }, line: { color: HU, width: .5 } }); T(s, t, cx - .4, cy - .15, .8, .3, { fontSize: 12, bold: true, color: BG, align: 'center', valign: 'middle' }); };
const src = (s, t) => T(s, t, .6, 6.5, 12.1, .36, { fontSize: 11, color: MUT, valign: 'bottom' });
const table = (s, rows, x, y, w, colW, o = {}) => {
  const { rowH = .5, fs: f = 14, right = false } = o, n = { type: 'none' };
  s.addTable(rows.map((r, i) => r.map((c, j) => { const cell = typeof c === 'object' ? c : { text: c };
    return { text: cell.text, options: { bold: i === 0 || j === 0, fontSize: f, color: INK, valign: 'middle', align: right && j ? 'right' : 'left', margin: [3, 8, 3, 0].map(v => v / 72),
      border: [n, n, { type: 'solid', pt: i === 0 ? 1.5 : .75, color: i === 0 ? THEME.dk1 : 'D5DAE3' }, n], ...cell.options } }; })), { x, y, w, colW, rowH }); };
const axis = { catAxisLabelFontFace: '+mn-lt', valAxisLabelFontFace: '+mn-lt', dataLabelFontFace: '+mn-lt', legendFontFace: '+mn-lt', catAxisLabelFontSize: 14, valAxisLabelFontSize: 12, dataLabelFontSize: 13,
  catAxisLabelColor: INK, valAxisLabelColor: MUT, dataLabelColor: INK, legendColor: INK, legendFontSize: 13, catGridLine: { style: 'none' }, valGridLine: { color: 'E3E7EE', size: .75 }, valAxisLineShow: false };
const bullets = (s, items, x, y, w, h, o = {}) => T(s, items.map((t, i) => ({ text: t, options: { bullet: { indent: 14 }, breakLine: i < items.length - 1, paraSpaceAfter: 7 } })), x, y, w, h, o);
const head = (s, t, x, y, w = 5) => T(s, t, x, y, w, .4, { fontSize: 18, bold: true });

// ---------------------------------------------------------------- shared diagrams and charts
const A = JSON.parse(fs.readFileSync('src/content/architectures.json', 'utf8')), K = 12.13 / 674;
const KIND = { q: [SOFT, GR], p: [BG, GR], m: [BG, INK], r: [AGS, AG], d: [HUS, HU], s: [AG, AG, BG], a: [SL, SL, BG] };
const rich = t => t.split(/(<b>.*?<\/b>|<br>)/).filter(Boolean).reduce((o, v) => { if (v === '<br>') o.at(-1).options.breakLine = true; else o.push({ text: v.replace(/<\/?b>/g, ''), options: { bold: v.startsWith('<b>') } }); return o; }, []);
const route = (s, pts, x0, y0, k, color, width, arrow, both) => pts.slice(1).forEach(([x2, y2], i) => { const [x1, y1] = pts[i], back = x2 < x1 || y2 < y1, end = arrow && i === pts.length - 2, start = both && i === 0;
  s.addShape(S.LINE, { x: x0 + Math.min(x1, x2) * k, y: y0 + Math.min(y1, y2) * k, w: Math.abs(x2 - x1) * k, h: Math.abs(y2 - y1) * k, line: { color, width, ...((back ? end : start) ? { beginArrowType: 'triangle' } : {}), ...((back ? start : end) ? { endArrowType: 'triangle' } : {}) } }); });
const diagram = (s, a, y0) => {
  a.nodes.filter(n => n[4] === 'g').forEach(([x, y, w, h]) => s.addShape(S.ROUNDED_RECTANGLE, { rectRadius: .08, x: .6 + x * K, y: y0 + y * K, w: w * K, h: h * K, fill: { color: BG }, line: { color: GR, width: 1.25, dashType: 'dash' } }));
  a.edges.forEach(e => { const both = typeof e.at(-1) === 'string'; route(s, both ? e.slice(0, -1) : e, .6, y0, K, MUT, 1.5, true, both); });
  a.nodes.filter(n => n[4] !== 'g').forEach(([x, y, w, h, k, t]) => { const [f, l, c = INK] = KIND[k]; box(s, rich(t), .6 + x * K, y0 + y * K, w * K, h * K, f, l, { fontSize: 14, color: c }); });
  a.labels.forEach(([x, y, t]) => T(s, t, .6 + x * K, y0 + (y - 12) * K, t.length * .098 + .15, .28, { fontSize: 13, color: MUT, valign: 'middle' })); };
const hex = { on: THEME.accent1, off: THEME.accent4 };
const barChart = (s, c, x, y, w, h, o = {}) => { const two = c.series.length > 1;
  s.addChart(p.charts.BAR, c.series.map((n, i) => ({ name: n, labels: c.labels, values: c.values[i] })), { x, y, w, h, barDir: 'bar', barGapWidthPct: 45, ...axis, chartColors: two ? [GR, AG] : c.labels.map((_, i) => c.hi.includes(i) ? hex.on : hex.off), catAxisOrientation: 'maxMin', valAxisHidden: true, valGridLine: { style: 'none' }, valAxisMinVal: 0, valAxisMaxVal: c.max, showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: `0.0"${c.unit}"`, showLegend: two, legendPos: 't', altText: c.title, ...o }); };

// ---------------------------------------------------------------- cover
section('Summary');
{ const s = slide('The RAG architectures playbook', 'RAG stands for retrieval-augmented generation: look things up first, then have the model answer from what was found. The nine small diagrams are the nine architectures in this deck. Orange marks a place where the model decides what happens next. The companion PDF has pseudocode, evidence, failure tables and sources.', 'Cover');
  s.addText('Nine common ways to help a language model answer from your documents, and how to choose', { placeholder: 'body' });
  A.forEach((a, i) => { const k = 1.62 / 674, x0 = 7.15 + i % 3 * 1.95, y0 = 1.55 + Math.floor(i / 3) * 1.6, dy = (.5 - a.h * k) / 2;
    a.edges.forEach(e => route(s, typeof e.at(-1) === 'string' ? e.slice(0, -1) : e, x0, y0 + dy, k, BG, 1, false));
    a.nodes.filter(n => n[4] !== 'g').forEach(([x, y, w, h, t]) => { const c = t === 'd' ? HU : 'ra'.includes(t) ? BG : AG; s.addShape(S.ROUNDED_RECTANGLE, { rectRadius: .02, x: x0 + x * k, y: y0 + dy + y * k, w: w * k, h: h * k, fill: { color: c }, line: { color: t === 'd' ? HU : BG, width: 1.25 } }); });
    T(s, a.name, x0, y0 + .6, 1.85, .3, { fontSize: 12, bold: true, color: BG }); });
  T(s, 'December 2026', .7, 6.65, 4, .3, { fontSize: 14, color: BG }); }

{ const s = slide('Each one is standard RAG with a change in one place', 'This is the idea that ties the deck together. Learn the middle row, then remember where each of the other eight changes it. Before the search: change the question. After the search: check the results. In the index: prepare the knowledge differently. Around the loop: let the model decide what to repeat.');
  const X = [0, 1, 2, 3, 4].map(i => .6 + i * 2.5375), W = 1.98, Y = 3.15, H = .85;
  ['Question', 'Search', 'Put results in the prompt', 'Model writes the answer', 'Answer'].forEach((t, i) => { const [f, l, c = INK] = KIND['qrpma'[i]]; if (i < 4) seg(s, X[i] + W, Y + H / 2, X[i + 1], Y + H / 2); box(s, t, X[i], Y, W, H, f, l, { fontSize: 16, bold: true, color: c }); });
  const dash = (x1, y1, x2, y2) => s.addShape(S.LINE, { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1), h: Math.abs(y2 - y1), line: { color: AG, width: 2, dashType: 'sysDash' } });
  const tag = (t, b, x, y, w) => box(s, [{ text: t, options: { bold: true, fontSize: 17, breakLine: true } }, { text: b, options: { fontSize: 14 } }], x, y, w, .95, AG, AG, { color: BG });
  dash(2.86, 2.55, 2.86, 3.5); tag('Before the search', 'Conversational, HyDE, Fusion, Adaptive', .95, 1.6, 3.82);
  dash(5.4, 2.55, 5.4, 3.5); tag('After the search', 'Corrective, Self-RAG', 5.1, 1.6, 2.9);
  dash(4.13, 4, 4.13, 4.6); tag('In the index', 'GraphRAG', 2.7, 4.6, 2.86);
  dash(6.66, 4, 6.66, 4.6); tag('Around the loop', 'Agentic: repeats any of it', 5.9, 4.6, 3.2);
  T(s, 'In the diagrams', .6, 6.08, 1.8, .34, { fontSize: 14, bold: true, valign: 'middle' });
  [['Search', 'r'], ['Model writes', 'm'], ['Model decides', 'd'], ['Ordinary code', 'p']].forEach(([t, k], i) => { const x = 2.7 + i * 2.1; s.addShape(S.ROUNDED_RECTANGLE, { rectRadius: .04, x, y: 6.15, w: .3, h: .2, fill: { color: KIND[k][0] }, line: { color: KIND[k][1], width: 1.25 } }); T(s, t, x + .42, 6.08, 1.6, .34, { fontSize: 14, valign: 'middle' }); }); }

// ---------------------------------------------------------------- choose
section('Choose');
{ const s = slide('Choose by what goes wrong, not by what is new', 'Collect about 50 wrong answers and name the most common cause. That cause points to one row. If two problems appear, fix the one that comes first in the process, because a better answer check cannot rescue a search that never found the passage.');
  table(s, [['What goes wrong', 'Try', 'Because it'], ['Nothing is built yet', '1. Standard RAG', 'Gives you a baseline, and may be enough'], ['Follow-up questions find nothing', '2. Conversational RAG', 'Turns each message into a full question'], ['Users and documents use different words', '3. HyDE', 'Searches with text that looks like an answer'], ['Broad questions miss relevant passages', '4. Fusion RAG', 'Searches from several angles'], ['Easy questions are slow, hard ones are poor', '5. Adaptive RAG', 'Spends effort only where it is needed'], ['It answers confidently from poor results', '6. Corrective RAG', 'Checks results and looks elsewhere'], ['Claims go beyond the sources', '7. Self-RAG', 'Checks the draft against the passages'], ['Answers need facts linked across documents', '8. GraphRAG', 'Stores the links, not just the text'], ['Questions need several steps or systems', '9. Agentic RAG', 'Plans its own searches']], .6, 1.4, 12.13, [5, 2.9, 4.23], { rowH: .51, fs: 16 }); }

{ const s = slide('Fix the basics before you add an architecture', 'Anthropic sells AI models and tested its own method. The figures are averages over several collections with one embedding model. Each bar includes the improvements above it. Hybrid search means embedding and keyword search together. A reranker reads the question with each passage and keeps the best ones. Anthropic also suggests that below about 200,000 tokens you can put everything in the prompt.');
  T(s, 'Searches that missed the relevant text in the top 20 results', .6, 1.45, 7.2, .4, { fontSize: 16, color: MUT });
  barChart(s, { title: 'Searches that missed the relevant text', labels: ['Embeddings alone', '+ context in each chunk', '+ keyword search', '+ reranking'], series: ['Missed'], values: [[5.7, 3.7, 2.9, 1.9]], hi: [3], unit: '%', max: 7 }, .5, 1.85, 7.4, 3.9, { layout: { x: .32, y: .03, w: .6, h: .94 } });
  T(s, 'Two thirds', 8.5, 1.55, 4.2, .75, { fontSize: 38, bold: true }); T(s, 'of the misses went away without changing the shape of the system', 8.5, 2.35, 4.2, .7, { color: MUT });
  head(s, 'Do these first', 8.5, 3.45, 4.2); bullets(s, ['Split at headings, not mid-thought', 'Say where each chunk came from', 'Search by meaning and by keyword', 'Rerank, then send the best 5 to 10', 'Allow “I could not find this”'], 8.5, 3.9, 4.2, 2.3);
  src(s, 'Source: Anthropic, September 2024. A vendor testing its own method. Average over several collections with one embedding model.'); }

// ---------------------------------------------------------------- the nine
section('The nine architectures');
A.forEach(a => { const s = slide(a.title, a.notes);
  T(s, `${a.n} of 9  ·  ${a.where}`, .6, .16, 6, .26, { fontSize: 12, bold: true, color: AG });
  diagram(s, a, 1.35 + (3.35 - a.h * K) / 2);
  head(s, 'Use it when', .6, 4.95, 4); bullets(s, a.use, .6, 5.36, 4.05, 1.1, { fontSize: 14 });
  head(s, 'Skip it when', 4.75, 4.95, 4); bullets(s, a.avoid, 4.75, 5.36, 3.85, 1.1, { fontSize: 14 });
  T(s, a.stat, 8.75, 4.86, 4, .55, { fontSize: 28, bold: true, color: AG, valign: 'middle' }); T(s, a.statText, 8.75, 5.45, 3.98, .95, { fontSize: 14 });
  src(s, 'Source: ' + a.short); });

// ---------------------------------------------------------------- compare
section('Compare and combine');
{ const s = slide('Every step away from standard RAG has a price', 'Calls are for a typical setup, counted by this playbook, and include writing the answer. Small means a cheaper, faster model is usually enough. Speed is a rough ranking, not a measurement.');
  const cut = { 7: '1 per passage, or 3+ if prompted' };
  table(s, [['', 'Model calls per question', 'Speed', 'Index work', 'Main weakness'], ...A.map(a => [`${a.n}. ${a.name}`, cut[a.n] || a.calls, a.speed, a.index, a.weak])], .6, 1.4, 12.13, [2.55, 2.95, 1.95, 1.98, 2.7].map(v => v), { rowH: .51, fs: 13 });
  src(s, 'Typical setups, counted and ranked by this playbook. Not measurements.'); }

{ const s = slide('Graphs pay off on multi-step questions, not simple ones', 'The chart shows one search per question with Qwen 2.5 7B. The graph bar is the best of five methods on each test, which favors the graph side. A different 2026 study by Han and others started from a stronger standard RAG score and found gains of about 3 points on multi-step questions and a loss of about 4 on simple ones. Test on your own questions.');
  T(s, 'Answers that contain the correct one. First three tests: simple. Last three: multi-step.', .6, 1.4, 8, .35, { fontSize: 14, color: MUT });
  barChart(s, { title: 'Answers that contain the correct one', labels: ['Natural Questions', 'PopQA', 'TriviaQA', 'HotpotQA', '2WikiMultiHopQA', 'MuSiQue'], series: ['Standard RAG', 'Best of five graph methods'], values: [[46.6, 32.1, 58.6, 19.0, 35.5, 21.0], [48.3, 32.8, 57.7, 46.7, 62.6, 48.0]], unit: '%', max: 75 }, .5, 1.75, 7.7, 4.7, { dataLabelFontSize: 12 });
  T(s, '$13.19', 8.7, 1.65, 4, .7, { fontSize: 38, bold: true }); T(s, 'to build Microsoft’s GraphRAG, per million tokens of documents', 8.7, 2.4, 4, .7, { color: MUT });
  T(s, '$2.85', 8.7, 3.3, 4, .7, { fontSize: 38, bold: true }); T(s, 'for HippoRAG2, a lighter graph method', 8.7, 4.05, 4, .4, { color: MUT });
  T(s, 'Another 2026 study found much smaller gains, about 3 points. Test on your own questions.', 8.7, 4.95, 4, 1.1, { bold: true });
  src(s, 'Sources: Fan and others, 2026 (chart and costs, with GPT-4o mini). Han and others, 2026 (smaller gains).'); }

{ const s = slide('Combine two or three, each at a different stage', 'These are not rival products. Each works at a different stage, so they combine. Be careful with pairs that do the same job, such as HyDE plus Fusion, or a corrective check inside an agent that already judges its results. Put each part behind a setting so that you can switch it off later.');
  const W = 2.8; [['Prepare the question', 'Conversational rewrite, Adaptive routing'], ['Search', 'Hybrid search, with HyDE or Fusion if needed'], ['Check the results', 'Reranking, then a Corrective check'], ['Write and verify', 'Sources cited, Self-RAG style check']].forEach(([t, b], i) => { const x = .6 + i * 3.11; if (i < 3) seg(s, x + W, 2.6, x + 3.11, 2.6); box(s, [{ text: t, options: { bold: true, fontSize: 17, breakLine: true } }, { text: b, options: { fontSize: 14 } }], x, 2, W, 1.2, AG, AG, { color: BG }); });
  seg(s, 11.33, 2, 11.33, 1.62, false, HU); seg(s, 11.33, 1.62, 2, 1.62, false, HU); seg(s, 2, 1.62, 2, 2, true, HU); T(s, 'Agentic: the model decides whether to repeat', 4.35, 1.45, 4.6, .34, { fontSize: 14, bold: true, align: 'center', valign: 'middle', fill: { color: BG } });
  table(s, [['Goal', 'Combine', 'How they share the work'], ['A support assistant', 'Conversational + Corrective', 'Follow-ups become searchable, and gaps go to a person'], ['Mixed traffic, tight budget', 'Adaptive + Standard + Agentic', 'Only the hard questions reach the agent'], ['Research in a large archive', 'Agentic + GraphRAG', 'Passage search for details, the graph for links and themes'], ['Specialist documents', 'HyDE + hybrid search', 'One brings in the wording, the other the exact terms']], .6, 3.65, 12.13, [3.2, 3.6, 5.33], { rowH: .52, fs: 15 }); }

// ---------------------------------------------------------------- run
section('Measure and run');
{ const s = slide('Trace a wrong answer back to the step that failed', 'Go through the questions from left to right and stop at the first no. Score search and writing separately, or you cannot tell which half to fix. Build a set of 50 to 100 real questions, with known answers and some that cannot be answered.');
  [['In your documents?', 'Add it, or say it is unknown'], ['Survived chunking?', 'Fix how files are read and split'], ['In the first 50 results?', 'Improve the question (2–4) or index (8)'], ['In the final prompt?', 'Fix reranking or the cut-off'], ['Used by the model?', 'Shorten the prompt, put it first'], ['Stayed within it?', 'Add an answer check (7)']].forEach(([q, f], i) => { const x = .6 + i * 2.055, w = 1.855; if (i < 5) seg(s, x + w, 2.15, x + 2.055, 2.15); box(s, q, x, 1.65, w, 1, SOFT, GR, { fontSize: 15, bold: true }); seg(s, x + w / 2, 2.65, x + w / 2, 3.2); T(s, 'No', x + w / 2 + .08, 2.76, .5, .3, { fontSize: 13, bold: true }); box(s, f, x, 3.2, w, 1.15, AGS, AG, { fontSize: 14 }); });
  head(s, 'Track four numbers', .6, 4.85, 5);
  [['Found', 'Did search return the right passage?'], ['Relevant', 'How much of the prompt was useful?'], ['Supported', 'Is every claim backed by a passage?'], ['Correct', 'Does it match the known answer?']].forEach(([a, b], i) => { const x = .6 + i * 3.08; T(s, a, x, 5.35, 2.8, .35, { fontSize: 17, bold: true, color: AG }); T(s, b, x, 5.72, 2.75, .6, { fontSize: 15 }); }); }

{ const s = slide('Protect the index, because the model will repeat it', 'Without a filter in the search, anyone who asks can get anything in the index. Prompt injection means text in a document that gives the model orders. No filter stops all of it, so limit what the system can do. The companion agent security playbook covers this in detail.');
  [['Who may see what', ['Apply access rights in the search, not in the prompt', 'Carry them into summaries, graphs, caches and history', 'Deleting a document must clear every copy']], ['Text that gives orders', ['Control who can add documents', 'Mark sources as data, not instructions', 'Read-only tools for agents, and a person’s approval for the rest']], ['Staying healthy', ['Update the index when documents change', 'Rebuild it fully for a new embedding model', 'Log enough to replay any answer']]].forEach(([h, l], i) => { const x = .6 + i * 4.14; s.addShape(S.ROUNDED_RECTANGLE, { rectRadius: .08, x, y: 1.55, w: 3.85, h: 3.45, fill: { color: SOFT }, line: { color: SOFT, width: .5 } }); T(s, h, x + .3, 1.8, 3.3, .4, { fontSize: 19, bold: true }); bullets(s, l, x + .3, 2.4, 3.3, 2.4); });
  T(s, 'Show people', .6, 5.45, 3, .4, { fontSize: 18, bold: true }); T(s, 'Sources next to each claim, a clear “I could not find this”, and progress when an answer takes time', 4.74, 5.45, 7.99, .8, { fontSize: 18 }); }

{ const s = slide('Three things to do this week', 'Stop as soon as the numbers are good enough. When a new model arrives, rerun the test set with the simplest version first, because some extra steps may no longer be needed.', 'Closing');
  [['Collect 50 questions', 'Real ones, with known answers, including a few your documents cannot answer'], ['Score standard RAG', 'Add keyword search and reranking first, and score search on its own'], ['Name the main failure', 'Then try the one architecture that addresses it, and keep it only if it wins']].forEach(([a, b], i) => { const x = .7 + i * 4.05; s.addShape(S.ROUNDED_RECTANGLE, { rectRadius: .06, x, y: 2.1, w: 3.75, h: 3.1, fill: { color: BG }, line: { color: BG, width: .5 } }); s.addText(String(i + 1), { shape: S.ROUNDED_RECTANGLE, rectRadius: .08, x: x + .3, y: 2.4, w: .55, h: .55, fill: { color: HU }, line: { color: HU, width: .5 }, fontSize: 16, bold: true, color: BG, align: 'center', valign: 'middle', margin: 0 }); T(s, a, x + .3, 3.2, 3.2, .4, { fontSize: 20, bold: true }); T(s, b, x + .3, 3.72, 3.15, 1.3, { fontSize: 16, color: MUT }); });
  T(s, 'Pseudocode, failure tables, checklist and all sources: RAG-architectures-playbook.pdf', .7, 6.15, 11.9, .4, { fontSize: 16, color: BG }); }

{ const s = slide('Sources', 'Most figures for a single architecture come from the people who proposed it, and many use models that have since been replaced. Results from different papers use different tests, so do not compare numbers across slides. The PDF lists all 18 sources.');
  const L = [['Lewis and others, 2020 (Standard RAG)', '2005.11401'], ['Anantha and others, 2020 (Conversational)', '2010.04898'], ['Gao and others, 2022 (HyDE)', '2212.10496'], ['Wang and others, 2024 (HyDE, retested)', '2407.01219'], ['Medrano and others, 2026 (Fusion, at Dell)', '2603.02153'], ['Jeong and others, 2024 (Adaptive)', '2403.14403'], ['Yan and others, 2024 (Corrective)', '2401.15884'], ['Asai and others, 2023 (Self-RAG)', '2310.11511'], ['Han and others, 2026 (RAG and GraphRAG)', '2502.11371'], ['Fan and others, 2026 (GraphRAG and agents)', '2604.09666'], ['Ferrazzi and others, 2026 (Agentic)', '2601.07711'], ['Anthropic, 2024 (search basics)', 'https://www.anthropic.com/news/contextual-retrieval']];
  L.forEach(([t, u], i) => { const url = u.startsWith('http') ? u : 'https://arxiv.org/abs/' + u; T(s, [{ text: t, options: { bold: true, breakLine: true } }, { text: url.replace(/https:\/\/(www\.)?/, ''), options: { hyperlink: { url }, color: AG } }], .6 + Math.floor(i / 6) * 6.2, 1.4 + i % 6 * .68, 5.9, .55, { fontSize: 14 }); });
  T(s, [{ text: 'The grouping, ratings, starting values and build order are this playbook’s recommendations, not findings from these sources.', options: { breakLine: true } }, { text: 'This is an independent project, not affiliated with, sponsored by or endorsed by any organization or project named in it.', options: { bold: true } }], .6, 5.75, 12.1, .7, { fontSize: 13, color: MUT }); }

// ---------------------------------------------------------------- write
async function workbook(chartXml) {
  const pts = (x, tag) => [...((x.match(new RegExp(`<c:${tag}>[\\s\\S]*?</c:${tag}>`)) || [''])[0]).matchAll(/<c:pt idx="\d+">\s*<c:v>([^<]*)<\/c:v>/g)].map(m => m[1]);
  const series = chartXml.match(/<c:ser>[\s\S]*?<\/c:ser>/g), cats = pts(series[0], 'cat'), vals = series.map(x => pts(x, 'val'));
  const str = (ref, t) => `<c r="${ref}" t="inlineStr"><is><t>${t}</t></is></c>`, col = i => String.fromCharCode(66 + i);
  const rows = [str('A1', 'Category') + series.map((x, i) => str(col(i) + 1, pts(x, 'tx')[0])).join(''), ...cats.map((c, r) => str('A' + (r + 2), c) + vals.map((v, i) => `<c r="${col(i)}${r + 2}"><v>${v[r]}</v></c>`).join(''))];
  const H = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>', M = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main', R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships', PR = 'http://schemas.openxmlformats.org/package/2006', CT = 'application/vnd.openxmlformats-officedocument.spreadsheetml', o = { createFolders: false }, w = new JSZip();
  w.file('[Content_Types].xml', `${H}<Types xmlns="${PR}/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="${CT}.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="${CT}.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="${CT}.styles+xml"/></Types>`, o);
  w.file('_rels/.rels', `${H}<Relationships xmlns="${PR}/relationships"><Relationship Id="rId1" Type="${R}/officeDocument" Target="xl/workbook.xml"/></Relationships>`, o);
  w.file('xl/workbook.xml', `${H}<workbook xmlns="${M}" xmlns:r="${R}"><sheets><sheet name="Sheet1" sheetId="1" r:id="rId1"/></sheets></workbook>`, o);
  w.file('xl/_rels/workbook.xml.rels', `${H}<Relationships xmlns="${PR}/relationships"><Relationship Id="rId1" Type="${R}/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="${R}/styles" Target="styles.xml"/></Relationships>`, o);
  w.file('xl/styles.xml', `${H}<styleSheet xmlns="${M}"><fonts count="1"><font><sz val="11"/><name val="Arial"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border/></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="1"><xf xfId="0"/></cellXfs></styleSheet>`, o);
  w.file('xl/worksheets/sheet1.xml', `${H}<worksheet xmlns="${M}"><sheetData>${rows.map((r, i) => `<row r="${i + 1}">${r}</row>`).join('')}</sheetData></worksheet>`, o);
  return w.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' });
}

(async () => {
  await p.writeFile({ fileName: OUT });
  const z = await JSZip.loadAsync(fs.readFileSync(OUT)); // pptxgenjs cannot write theme colors, so set them here
  for (const f of Object.keys(z.files).filter(f => /^ppt\/theme\/theme\d+\.xml$/.test(f))) {
    let x = await z.file(f).async('string'); const { name, ...cols } = THEME;
    x = x.replace(/<a:clrScheme[\s\S]*?<\/a:clrScheme>/, `<a:clrScheme name="${name}">` + ['dk1', 'lt1', 'dk2', 'lt2', 'accent1', 'accent2', 'accent3', 'accent4', 'accent5', 'accent6', 'hlink', 'folHlink'].map(k => `<a:${k}><a:srgbClr val="${cols[k]}"/></a:${k}>`).join('') + '</a:clrScheme>');
    z.file(f, x); }
  const dropFolders = zip => Object.keys(zip.files).filter(f => zip.files[f].dir).forEach(f => { delete zip.files[f]; });
  // pptxgenjs points bar and line charts at a third axis that it never declares
  for (const f of Object.keys(z.files).filter(f => /^ppt\/charts\/chart\d+\.xml$/.test(f))) {
    const x = await z.file(f).async('string'), known = new Set([...x.matchAll(/<c:(?:cat|val|ser|date)Ax>\s*<c:axId val="(\d+)"/g)].map(m => m[1]));
    // Keynote rejects the workbook pptxgenjs embeds and then draws no chart, so write a minimal one from the same data
    const rel = await z.file(f.replace('charts/', 'charts/_rels/') + '.rels').async('string');
    z.file('ppt/embeddings/' + rel.match(/embeddings\/([^"]+\.xlsx)/)[1], await workbook(x));
    z.file(f, x.replace(/<c:axId val="(\d+)"\/>/g, (m, id) => known.has(id) ? m : '')); }
  // pptxgenjs can give two shapes on a slide the same id
  for (const f of Object.keys(z.files).filter(f => /^ppt\/slides\/slide\d+\.xml$/.test(f))) {
    let n = 0; z.file(f, (await z.file(f).async('string')).replace(/(<p:cNvPr id=")\d+"/g, (m, a) => `${a}${++n}"`)); }
  dropFolders(z);
  fs.writeFileSync(OUT, await z.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' })); console.log('wrote', OUT);
})();
