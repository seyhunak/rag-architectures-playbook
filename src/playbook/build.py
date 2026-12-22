"""Builds build/playbook.html, which render.js prints to PDF. Run from the repo root."""
import html, json, os, re
INK,MUT,LINE,SOFT='#141a26','#566072','#d5dae3','#f2f4f8'
AG,HU='#3d348b','#e8590c'; AGS,HUS='#eceafa','#fdeadf'; S1,S2='#a3adbd','#2f3a4f'

def fo(x,y,w,h,t,cls=''):
    return f'<foreignObject x="{x}" y="{y}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" class="fo {cls}" style="height:{h}px"><span>{t}</span></div></foreignObject>'
def box(x,y,w,h,t,fill,stroke,cls=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'+fo(x+5,y+2,w-10,h-4,t,cls)
def tx(x,y,t,a='start',s=11.5,f=INK,w=400): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{s}" fill="{f}" font-weight="{w}">{t}</text>'
def ln(x1,y1,x2,y2,c=MUT,w=1.4): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" marker-end="url(#a)"/>'
def path(d,c=MUT,w=1.4): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" marker-end="url(#a)"/>'
def dia(x,y,r,f=HU,t=''): return f'<path d="M{x} {y-r}L{x+r} {y}L{x} {y+r}L{x-r} {y}Z" fill="{f}"/>'+(tx(x,y+4,t,'middle',11,'#fff',700) if t else '')
DEFS=f'<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L8 4L0 8Z" fill="{MUT}"/></marker></defs>'
def svg(h,c,label,w=674): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{html.escape(label)}">{DEFS}{c}</svg>'
def fig(title,s,cap=''): return f'<figure><figcaption class="ft">{title}</figcaption>{s}'+(f'<div class="cap">{cap}</div>' if cap else '')+'</figure>'
def bar(x,y,w,h,f):
    r=min(4,w/2); return f'<path d="M{x} {y}H{x+w-r}Q{x+w} {y} {x+w} {y+r}V{y+h-r}Q{x+w} {y+h} {x+w-r} {y+h}H{x}Z" fill="{f}"/>'
def table(head,rows,widths,cls=''):
    c=''.join(f'<col style="width:{w}%">' for w in widths)
    o=f'<table class="{cls}"><colgroup>{c}</colgroup><thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in head)+'</tr></thead><tbody>'
    for r in rows: o+=f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{v}</td>' for v in r[1:])+'</tr>'
    return o+'</tbody></table>'
P=[]
def page(body,sec=''):
    n=len(P)+1
    P.append(f'<section class="page"><div class="body">{body}</div><footer><span>RAG architectures playbook</span><span>{sec}</span><span>{n}</span></footer></section>')
def h1(i,t): return f'<h1 id="s{i}">{i}. {t}</h1>'
A=json.load(open('src/content/architectures.json',encoding='utf-8'))
sup=lambda t: re.sub(r'\{(\d+)\}',r'<sup>\1</sup>',t)
STYLE={'q':(SOFT,'#b9c1ce',''),'p':('#fff',S1,''),'m':('#fff',INK,''),'r':(AGS,AG,''),'d':(HUS,HU,''),'s':(AG,AG,'w'),'a':(S2,S2,'w b')}
def diagram(a):
    """Draws the nodes and edges that the slide deck also uses."""
    s=''
    for x,y,w,h,k,t in a['nodes']:
        if k=='g': s+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="none" stroke="{S1}" stroke-width="1.2" stroke-dasharray="4 4"/>'
    for e in a['edges']:
        pts=e if not isinstance(e[-1],str) else e[:-1]
        d='M'+'L'.join(f'{x} {y}' for x,y in pts)
        s+=path(d).replace('/>',' marker-start="url(#a)"/>') if isinstance(e[-1],str) else path(d)
    for x,y,w,h,k,t in a['nodes']:
        if k!='g': f,st,c=STYLE[k]; s+=box(x,y,w,h,t,f,st,c)
    for x,y,t in a['labels']: s+=tx(x,y,t,s=12,f=MUT)
    return svg(a['h'],s,a['name']+': '+a['tag']+'. '+' '.join(a['how']))
def num(v,u,whole=False): return (f'{v:.0f}' if whole else f'{v:.1f}')+u
def chart(c,left=214,width=370):
    S=c['series']; two=len(S)>1; bh=11 if two else 17; gap=(len(S)*bh+9) if two else 25; wh=all(float(v).is_integer() for r in c['values'] for v in r)
    s=''; y=0; k=width/c['max']
    if two:
        for i,n in enumerate(S): s+=f'<rect x="{left+i*190}" y="0" width="11" height="11" rx="2" fill="{[S1,AG][i]}"/>'+tx(left+17+i*190,10,n,s=12)
        y=22
    y0=y
    for j,l in enumerate(c['labels']):
        s+=tx(left-10,y+(len(S)*bh)/2+4,l,'end',12.3)
        for i in range(len(S)):
            v=c['values'][i][j]; f=[S1,AG][i] if two else (AG if j in c['hi'] else S1); yy=y+i*(bh+1)
            s+=bar(left,yy,v*k,bh,f)+tx(left+v*k+7,yy+bh-1.5 if two else yy+13,num(v,c['unit'],wh),w=700,s=11.4 if two else 11.8)
        y+=gap
    s+=f'<line x1="{left}" y1="{y0-3}" x2="{left}" y2="{y-6}" stroke="{MUT}"/>'
    return svg(y-4,s,c['title']+'. '+' '.join(f"{l}: "+', '.join(f'{n} {num(c["values"][i][j],c["unit"],wh)}' for i,n in enumerate(S))+'.' for j,l in enumerate(c['labels'])))
def pseudo(L): return '<pre class="code">'+re.sub(r'(#.*)',r'<i>\1</i>',html.escape('\n'.join(L),quote=False))+'</pre>'
ul=lambda L: '<ul>'+''.join(f'<li>{t}</li>' for t in L)+'</ul>'
KEY='<div class="key wrap">'+''.join(f'<span><i style="background:{f};border:1.3px solid {s}"></i>{t}</span>' for f,s,t in [(AGS,AG,'Search'),('#fff',INK,'Model writes'),(HUS,HU,'Model decides'),('#fff',S1,'Ordinary code')])+'</div>'

# ---------- 1 cover: the nine diagrams, drawn small
W='#fff'; fnt='style="font-family:Archivo"'
s=''
for i,a in enumerate(A):
    k=.292; ox=60+i%3*238; oy=470+i//3*176; dy=(118-a['h']*k)/2
    g=''
    for e in a['edges']:
        pts=e if not isinstance(e[-1],str) else e[:-1]
        g+='<path d="M'+'L'.join(f'{x} {y}' for x,y in pts)+f'" fill="none" stroke="{W}" stroke-width="5"/>'
    for x,y,w,h,t,_ in a['nodes']:
        if t=='g': g+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="none" stroke="{W}" stroke-width="4" stroke-dasharray="12 10"/>'
        elif t=='d': g+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{HU}" stroke="{HU}" stroke-width="7"/>'
        else: g+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{W if t in "ra" else AG}" stroke="{W}" stroke-width="7"/>'
    s+=f'<g transform="translate({ox} {oy+dy:.1f}) scale({k})">{g}</g><text x="{ox}" y="{oy+138}" font-size="15" font-weight="600" fill="{W}" {fnt}>{a["n"]}. {a["name"]}</text>'
P.append(f"""<section class="page cover"><svg viewBox="0 0 794 1123" width="794" height="1123" aria-hidden="true">{s}</svg>
<div class="ct"><h1>The RAG architectures playbook</h1><p>Nine common ways to help a language model answer from your documents, and how to choose between them</p></div>
<div class="cb"><span><i class="d"></i>The model makes a decision</span><span class="r">December 2026</span></div></section>""")

# ---------- 2 summary
toc=[('Start here',[('map','Find your architecture',3),('base','Fix the basics first',4)]),('The nine architectures',[(f's{a["n"]}',f'{a["n"]}. {a["name"]}',4+a['n']) for a in A]),('Decide and run',[('side','Side by side',14),('ev','What the evidence says',15),('mix','Combine them',16),('test','Measure and diagnose',17),('prod','Run it safely',18),('plan','Build in this order',19),('ck','Checklist',20),('src','Sources',21)])]
page(f"""<h1 class="plain">The short version</h1>
<p class="lead">Language models do not know your documents, and will not always say so. Retrieval-augmented generation (RAG) looks things up first, then has the model answer from what it found.</p>
<p>RAG has many named variations, and lists of them differ. This playbook covers nine that come up often and trace back to published work. Each one is standard RAG with a change in one place.</p>
<h2>Five rules</h2>
<ol class="rules">
<li><b>Start with standard RAG and measure it.</b> Without a baseline you cannot tell whether anything else helped.</li>
<li><b>Fix search before adding steps.</b> Better chunks, keyword search and a reranker often do more than a new architecture.</li>
<li><b>Choose by how it fails.</b> Look at 50 wrong answers, name the most common cause and pick the architecture that addresses it.</li>
<li><b>Add one change at a time.</b> Keep it only if it wins on your own questions, at a cost you accept.</li>
<li><b>Count the whole price.</b> Extra model calls, waiting time, index building and upkeep all belong in the comparison.</li></ol>
<div class="two"><div><h2>Who this is for</h2><p>Engineers and architects who build question answering, search or assistants over their own content, and the product leads who decide what to fund.</p>
<h2>How to use it</h2><p>Find your problem on <a href="#map">page 3</a>. Each architecture then has one page with a diagram, pseudocode, evidence and common failures. The pseudocode shows the idea and is not meant to be run as is.</p>
<h2>How to read the diagrams</h2>{KEY}<p class="small">Orange marks the places where the model, not your code, chooses what happens next. More orange means more flexible and less predictable.</p></div>
<nav class="tight">"""+''.join(f'<h2>{g}</h2>'+''.join(f'<a href="#{i}"><span>{t}</span><span>{p}</span></a>' for i,t,p in L) for g,L in toc)+'</nav></div>','Summary')

# ---------- 3 map
s=''; X=[0,141,282,423,564]
for x,t,k in zip(X,['Question','Search','Put results in the prompt','Model writes the answer','Answer'],'qrpma'): f,st,c=STYLE[k]; s+=box(x,92,110,46,t,f,st,c)
for x in X[:-1]: s+=ln(x+110,115,x+141,115)
def tag(x,y,w,t,sub): return f'<rect x="{x}" y="{y}" width="{w}" height="46" rx="5" fill="{AG}"/>'+fo(x+4,y+2,w-8,42,f'<b>{t}</b><br>{sub}','w s')
s+=tag(30,22,192,'Before the search','2 Conversational, 3 HyDE,<br>4 Fusion, 5 Adaptive').replace('height="46"','height="52"').replace('height="42"','height="48"').replace('height:42px','height:48px')+f'<path d="M125.500 74V108" stroke="{AG}" stroke-width="2" stroke-dasharray="3 3"/>'
s+=tag(300,22,176,'After the search','6 Corrective, 7 Self-RAG')+f'<path d="M266.500 45H300M266.500 45V108" fill="none" stroke="{AG}" stroke-width="2" stroke-dasharray="3 3"/>'
s+=tag(108,166,176,'In the index','8 GraphRAG')+f'<path d="M196 138V166" stroke="{AG}" stroke-width="2" stroke-dasharray="3 3"/>'
s+=tag(400,166,216,'Around the loop','9 Agentic: repeats any of it')+f'<path d="M337 138V189H400" fill="none" stroke="{AG}" stroke-width="2" stroke-dasharray="3 3"/>'
page(f"""<h1 id="map">Find your architecture</h1>
<p class="lead">Every architecture here is standard RAG with a change in one of four places. Find where your system goes wrong, and you have a short list.</p>
{fig('Standard RAG, and where the other eight change it',svg(216,s,'Standard RAG goes from question to search to prompt to model to answer. Conversational, HyDE, Fusion and Adaptive change what happens before the search. Corrective and Self-RAG check afterwards. GraphRAG changes the index. Agentic RAG repeats the loop.'))}
<h2>Start from the problem you can see</h2>
{table(['What goes wrong','Try','Because it'],[
['Nothing yet, because nothing is built','1. Standard RAG','Gives you a baseline, and may be enough'],
['Follow-up questions find nothing','2. Conversational RAG','Turns “what about that one?” into a full question'],
['Users and documents use different words','3. HyDE','Searches with text that looks like an answer'],
['Broad questions miss relevant passages','4. Fusion RAG','Searches from several angles'],
['Easy questions are slow, or hard ones are poor','5. Adaptive RAG','Spends effort only where it is needed'],
['It answers confidently from poor results','6. Corrective RAG','Checks results and looks elsewhere'],
['Answers include claims the sources do not support','7. Self-RAG','Checks the draft against the passages'],
['Answers need facts linked across documents','8. GraphRAG','Stores the links, not just the text'],
['Questions need several steps or systems','9. Agentic RAG','Plans its own searches']],[42,22,36])}
<h2>Before you choose any of them</h2>
<ul><li><b>Is there enough text to need search?</b> Anthropic suggests that below about 200,000 tokens, or 500 pages, you can put everything in the prompt.<sup>2</sup></li>
<li><b>Is the answer in a database?</b> Totals, counts and current status belong in a query, not in a search over documents.</li>
<li><b>Is the problem style or format?</b> RAG adds knowledge. Instructions, examples or fine-tuning change how the model writes.</li></ul>
<div class="call"><b>Two problems at once?</b> Fix the earlier one first. A better answer check cannot rescue a search that never found the passage.</div>""",'Find your architecture')

# ---------- 4 basics
c={'title':'Searches that missed the relevant text in the top 20 results','labels':['Embeddings alone','+ context added to each chunk','+ keyword search','+ reranking'],'series':['Missed'],'values':[[5.7,3.7,2.9,1.9]],'hi':[3],'unit':'%','max':8}
page(f"""<h1 id="base">Fix the basics first</h1>
<p class="lead">These improvements work with every architecture in this playbook. Make them before you add a more complex one.</p>
{fig(c['title'],chart(c),'Source: Anthropic, September 2024.<sup>2</sup> Average over several collections with one embedding model. Anthropic sells AI models. Lower is better.')}
<p>Together, three ordinary improvements to search removed two thirds of the misses. None of them changes the shape of the system.</p>
<h2>What to get right</h2>
{table(['Part','A sensible start','Watch for'],[
['Reading documents','Extract headings, tables and page numbers, not just text','Scans and tables that turn into nonsense'],
['Chunks','300 to 500 words, split at headings, with a little overlap','Chunks that make no sense when read alone'],
['Context','Add the document title and section to each chunk, or a one-line summary written by a model','“It rose 3%” with no hint of what “it” is'],
['Labels','Store source, date, owner and who may see it','Old versions that outrank current ones'],
['Hybrid search','Run embedding and keyword search together, and merge by rank','Codes and names that embeddings miss'],
['Reranking','Fetch 20 to 100 chunks, let a reranker pick the best 5 to 10','Extra delay, so measure it'],
['The prompt','Answer only from the sources, cite them, and say when they do not have the answer','Answers with no citation']],[17,48,35])}
<h2>More text is not always better</h2>
<p>Researchers found that models used information best when it sat at the start or end of a long input, and worst when it was in the middle.<sup>17</sup> Newer models may do better, but a short, relevant prompt is also cheaper. Put the strongest passages first.</p>
<div class="call"><b>Words you will see throughout.</b> An <b>embedding</b> is a list of numbers that stands for the meaning of a text, so similar texts can be found. <b>Keyword search</b>, often BM25, matches the words themselves. A <b>reranker</b> is a small model that reads the question and a passage together and scores the fit. It is slower than search, but more accurate.</div>
<p class="small">The sizes and counts in the table are this playbook’s starting points. Tune them on your own documents.</p>""",'Fix the basics first')

# ---------- 5 to 13, one page each
for a in A:
    page(f"""<div class="arch"><div class="kick">{a['where']}</div>"""+h1(a['n'],a['name'])+f"""
<p class="lead">{a['lead']}</p>
{fig(a['tag'],diagram(a))}
<div class="two wide"><div><h2>How it works</h2><ol>{''.join(f'<li>{t}</li>' for t in a['how'])}</ol></div>
<div><h2>Use it when</h2>{ul(a['use'])}<h2>Skip it when</h2>{ul(a['avoid'])}</div></div>
{pseudo(a['code'])}
{fig(a['chart']['title'],chart(a['chart']),sup(a['chartsrc']))}
<p>{sup(a['evidence'])}</p>
{table(['When it fails','What to do'],a['fail'],[38,62])}</div>""",a['name'])

# ---------- 14 side by side
page(f"""<h1 id="side">Side by side</h1>
<p class="lead">Read this as a price list. Each step away from standard RAG buys something specific and costs something every time.</p>
{table(['Architecture','Model calls per question','Speed','Work to build the index','Best for','Main weakness'],[[f"{a['n']}. {a['name']}",a['calls'],a['speed'],a['index'],a['best'],a['weak']] for a in A],[17,16,13,15,20,19],'cmp')}
<p class="small">Calls are for a typical setup, counted by this playbook, and include writing the answer. “Small” means a cheaper, faster model is usually enough. Speed is a rough ranking, not a measurement.</p>
<h2>If you can only remember three</h2>
{table(['Situation','Choice','Then add'],[
['A help center or internal wiki','Standard RAG with hybrid search and reranking','Conversational, if it is a chat'],
['A regulated field, where a wrong answer costs money','Corrective RAG with approved sources','A check of every claim against its source'],
['Research across many systems','Agentic RAG with step and cost limits','Adaptive routing, so easy questions stay cheap']],[34,38,28])}
<h2>Questions to settle before you pay for complexity</h2>
<ul><li>How long will people wait? Two seconds and thirty seconds lead to different designs.</li>
<li>What does a wrong answer cost, compared with “I could not find that”?</li>
<li>How often do the documents change? This matters most for GraphRAG.</li>
</ul>
<div class="call"><b>Work out your own bill.</b> Multiply questions per month by tokens read per question and the price per token. An agent that reads three times as much costs about three times as much for reading, even on easy questions.</div>""",'Side by side')

# ---------- 15 evidence
c={'labels':['Natural Questions','PopQA','TriviaQA','HotpotQA','2WikiMultiHopQA','MuSiQue'],'series':['Standard RAG','Best of five graph methods'],'values':[[46.6,32.1,58.6,19.0,35.5,21.0],[48.3,32.8,57.7,46.7,62.6,48.0]],'unit':'%','max':100,'title':'Correct answers'}
page(f"""<h1 id="ev">What the evidence says</h1>
<p class="lead">Papers that introduce a method usually show it winning. Later comparisons by other teams are more mixed, and more useful.</p>
{fig('Answers that contain the correct one: simple questions (top three) and multi-step questions (bottom three)',chart(c),'Source: Fan and others, 2026, one search per question, Qwen 2.5 7B.<sup>13</sup> The graph bar shows the best of five methods for each test, which favors the graph side.')}
<p>On simple questions a graph changed little. On multi-step questions it more than doubled the score on two of three tests. The study in section 8, where standard RAG started from a far higher score, found much smaller gains. Test it on your own questions.<sup>12</sup></p>
<h2>What building a graph costs</h2>
{table(['Method','Build time per million tokens','Build cost per million tokens','Tokens read per question'],[['Microsoft GraphRAG','1.72 hours','$13.19','22,160'],['HippoRAG2','1.19 hours','$2.85','3,229'],['LinearRAG','0.68 hours','$0','4,600']],[31,25,25,19],'num')}
<p class="small">Same study, on Natural Questions, using GPT-4o mini.<sup>13</sup> LinearRAG needs no language model to build its graph.</p>
<h2>What independent tests add</h2>
{table(['Claim you may hear','What a later study found'],[
['“Fusion finds more, so answers improve”','Dell found no reliable gain after reranking, on 115 questions.<sup>7</sup>'],
['“Agents make pipelines obsolete”','The agent won at rewording questions and lost at picking passages, while reading up to 3.6 times as much.<sup>15</sup>'],
['“A graph beats plain search”','It depends on the question. Plain RAG did better on single facts, graphs on multi-step ones.<sup>12</sup>'],
['“Agents remove the need for a graph”','Agents narrowed the gap, but graphs led on complex questions.<sup>13</sup>']],[34,66])}
<h2>How to read a RAG benchmark</h2>
<ul><li><b>Check the baseline.</b> Beating plain embedding search is easy. Beating hybrid search with a reranker is not.</li>
<li><b>Check the judge.</b> When a model compared two summaries, swapping their order could change the winner.<sup>12</sup></li>
<li><b>Check the age.</b> Many results here use models from 2020 to 2024. Newer ones may need less help.</li></ul>""",'What the evidence says')

# ---------- 16 combine
s=''; cols=[('Prepare the question','Conversational rewrite,<br>Adaptive routing',AG,'w'),('Search','Hybrid search, with<br>HyDE or Fusion if needed',AG,'w'),('Check the results','Reranking, then<br>a Corrective check',AG,'w'),('Write and verify','Answer with sources,<br>Self-RAG style check',AG,'w')]
for i,(t,b,f,c) in enumerate(cols):
    x=i*172; s+=box(x,34,158,66,f'<b>{t}</b><br>{b}',f,f,'w s')+(ln(x+158,67,x+172,67) if i<3 else '')
s+=box(172,128,158,46,'<b>Index:</b> chunks, plus a graph if links matter',AGS,AG,'s')+ln(251,128,251,100)
s+=f'<path d="M595 34V14H79V34" fill="none" stroke="{HU}" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#a)"/>'+f'<rect x="222" y="4" width="230" height="20" fill="#fff"/>'+tx(337,18,'Agentic: the model decides whether to repeat','middle',12,HU,650)
page(f"""<h1 id="mix">Combine them</h1>
<p class="lead">These are not nine rival products. Most real systems use two or three together, because each one works at a different stage.</p>
{fig('Where each architecture fits in one system',svg(178,s,'Prepare the question with a conversational rewrite and adaptive routing. Search with hybrid search, HyDE or Fusion. Check with reranking and a corrective check. Write and verify. An agent can repeat the loop.'))}
<h2>Combinations that make sense</h2>
{table(['Goal','Combine','How the parts share the work'],[
['A support assistant','Conversational + Corrective','The rewrite makes follow-ups searchable. The check sends gaps to a person or a second source.'],
['Mixed traffic, tight budget','Adaptive + Standard + Agentic','Most questions take the cheap route. Only the hard ones reach the agent.'],
['Research over a large archive','Agentic + GraphRAG','The agent gets two tools: passage search for details, and the graph for links and themes.'],
['Specialist documents, everyday questions','HyDE + hybrid search','The made-up answer brings in specialist wording. Keywords catch the exact terms.'],
['Long reports with citations','Agentic + Self-RAG style check','The agent collects evidence. A separate check removes claims without support.']],[25,27,48])}
<h2>Combinations to question</h2>
{table(['Combination','Why to be careful'],[
['HyDE and Fusion together','Both add guesses before the search. The cost and the drift add up, and they fix similar problems.'],
['Corrective checks inside an agent','The agent already judges its results. Improve its instructions or its reranker first.'],
['GraphRAG for a set of short FAQs','There are few links to find, and the index costs far more to build.'],
['Several checks by the same model','A model tends to miss the same mistake twice. Use a different model or a plain rule.']],[33,67])}
<div class="call"><b>Add parts so that you can remove them.</b> Put each one behind a setting. When a better model or index arrives, switch parts off one by one and see which still earn their cost.</div>""",'Combine them')

# ---------- 17 measure
page(f"""<h1 id="test">Measure and diagnose</h1>
<p class="lead">Test search and writing separately. If you only score the final answer, you cannot tell which half to fix.</p>
<h2>Build a small test set</h2>
<ul><li>Collect 50 to 100 real questions. For each, note the correct answer and the passages that contain it.</li>
<li>Include follow-ups, vague questions, multi-step ones and some that your documents cannot answer.</li>
<li>Run it on every change. Keep a second set that you look at rarely, so that you do not tune to the test.</li></ul>
<h2>Four numbers to track</h2>
{table(['Measure','Question it answers','How to get it','If it is low'],[
['Found (recall)','Did search return the right passage?','Compare with your noted passages','Fix chunks, hybrid search, question rewriting'],
['Relevant (precision)','How much of the prompt was useful?','Share of passages that helped','Add a reranker, send fewer passages'],
['Supported (faithfulness)','Is every claim backed by a passage?','A model checks claims, people check a sample','Tighten the prompt, add an answer check'],
['Correct','Does it match the known answer?','People, or a model checked against people','Look at the three above first']],[21,27,27,25])}
<p>Open tools can score several of these without reference answers. Ragas is a well-known example.<sup>18</sup> Track time and cost per question next to them.</p>
<h2>Find the cause of a wrong answer</h2>
{table(['Check in this order','If the answer is no'],[
['1. Is the information in your documents?','Add it, or have the system say it does not know. No architecture fixes this.'],
['2. Did it survive extraction and chunking?','Fix how the file is read and split.'],
['3. Was the right chunk in the first 50 results?','Improve the question (2 to 4) or the index (8).'],
['4. Did it reach the final prompt?','Fix reranking, duplicates or the cut-off.'],
['5. Did the model use it?','Shorten the prompt, put the passage first, try another model.'],
['6. Did the model stay within it?','Add a check on the answer (7), or stricter instructions.']],[42,58])}
<h2>Is the difference real?</h2>
<p>With 100 questions, a change from 80 to 83 correct can easily be chance. Look at the questions that changed from wrong to right and from right to wrong. If both lists are about as long, you have not improved anything yet.</p>
<div class="call"><b>Check the judge too.</b> Have a person score 50 answers and compare. If the model judge disagrees with people often, fix the judge before you trust its numbers.</div>""",'Measure and diagnose')

# ---------- 18 production
page(f"""<h1 id="prod">Run it safely</h1>
<p class="lead">A RAG system can show anything in its index to anyone who asks, unless you stop it before the search.</p>
<h2>Who may see what</h2>
<ul><li><b>Filter in the search, not in the prompt.</b> Apply the user’s access rights in the query, so hidden documents never reach the model.</li>
<li><b>Carry rights through every copy.</b> Summaries, graphs, caches and chat histories need the same limits as their sources.</li>
<li><b>Remove means remove.</b> When a document is deleted or restricted, update the index, the graph and the caches too.</li></ul>
<h2>Text that gives orders</h2>
<p>A document can contain instructions aimed at the model, planted by anyone who can edit or upload it. This is called prompt injection, and no filter stops all of it.</p>
{table(['Architecture','Extra exposure','Limit it by'],[
['All nine','Hostile text in an indexed document','Controlling who can add documents, and marking sources as data'],
['Conversational','An injected line stays in the history','Expiring history, and not storing retrieved text as conversation'],
['Corrective','Web results, and questions sent outside','Approved sites only, private details removed'],
['GraphRAG','One false document can spread into many summaries','Keeping links to sources, so you can trace and rebuild'],
['Agentic','Text can trigger actions','Read-only tools, and a person’s approval for anything else']],[18,38,44])}
<p>The companion <a href="https://github.com/seyhunak/agent-security-playbook">agent security playbook</a> covers these controls in detail.</p>
<h2>Keep it healthy</h2>
{table(['Watch','Warning sign','Do'],[
['Age of the index','Answers quote replaced documents','Update on change, show dates next to sources'],
['“Not found” rate','A sudden rise or fall','Check recent changes to documents and prompts'],
['Time and cost per question','The slowest 5% get slower','Cap steps, cache frequent questions per access group'],
['Citations people open','Nobody clicks, or many report errors','Review a weekly sample of answers with sources'],
['Embedding model','A new version is released','Rebuild the whole index. Never mix versions']],[24,33,43])}
<h2>What to show people</h2>
<p>Show sources next to each claim, and a clear “I could not find this” with a next step. For slow architectures, show what is happening and offer a way to stop.</p>
<div class="call"><b>Record enough to replay an answer:</b> the question, every rewrite, the passages with their scores, the prompt, the model version and the reply. Protect these logs like the documents they quote.</div>""",'Run it safely')

# ---------- 19 plan
steps=[('Baseline','Standard RAG and a test set'),('Search','Hybrid, context, reranking'),('Diagnose','Name the main failure'),('One change','The matching architecture'),('Prove it','Compare, keep or remove')]
s=''
for i,(t,b) in enumerate(steps):
    x=i*137; s+=box(x,4,126,58,f'<b>{t}</b><br>{b}',AGS if i!=2 else HUS,AG if i!=2 else HU,'s')+(ln(x+126,33,x+137,33) if i<4 else '')
s+=path('M611 62V88H337V62')+tx(474,104,'Repeat only while it still helps','middle',12,MUT)
page(f"""<h1 id="plan">Build in this order</h1>
<p class="lead">Each step gives you something that works. Stop as soon as the numbers are good enough.</p>
{fig('From first version to the right architecture',svg(110,s,'Baseline, search, diagnose, one change, prove it, then repeat while it helps.'))}
{table(['Step','Done when','Common mistake'],[
['1. Baseline','50 or more test questions are scored, and wrong answers are saved','Testing with questions the team invented in an hour'],
['2. Search','Hybrid search and reranking are in, and the right passage is usually found','Judging search by reading final answers'],
['3. Diagnose','You can say “most failures are caused by …” with examples','Choosing an architecture because it is new'],
['4. One change','A single architecture is added behind a setting','Adding three at once and not knowing which one helped'],
['5. Prove it','Quality, time and cost are compared on the same questions','Keeping it because it took effort to build']],[16,45,39])}
<h2>From diagnosis to change</h2>
{table(['If most failures are','Add','Do not bother with'],[
['Follow-up questions','2. Conversational','A graph or an agent'],
['Wording that does not match','Hybrid search first, then 3. HyDE or 4. Fusion','A larger answering model'],
['Slow or costly easy questions','5. Adaptive','More checks'],
['Missing or poor sources','Better documents first, then 6. Corrective','Rewording the question'],
['Claims without support','A stricter prompt, then a 7. Self-RAG style check','More passages'],
['Linked facts or whole-collection themes','8. GraphRAG on one collection','Bigger chunks'],
['Several steps or several systems','9. Agentic, with limits','A fixed chain for every case']],[32,41,27])}
<h2>Signs that you can stop</h2>
<div class="two"><div>{ul(['The remaining errors come from the documents, not the system','The last two changes made no clear difference'])}</div><div>{ul(['People use the answers without checking elsewhere','Slower answers would cost more than the errors'])}</div></div>
<div class="call"><b>When a new model arrives, go back to step 1.</b> Rerun the test set with the simplest version first. Stronger models can make some of the extra steps unnecessary.</div>
<p class="small">This order, the table and the thresholds are this playbook’s recommendations, not findings from the cited studies.</p>""",'Build in this order')

# ---------- 20 checklist
ck=lambda t,L: f'<h2>{t}</h2><ul class="ck">'+''.join(f'<li>{x}</li>' for x in L)+'</ul>'
page(f"""<h1 id="ck">Checklist</h1>
<p class="lead">Print this page. An open box in the first column matters more than any choice of architecture.</p>
<div class="two"><div>
{ck('Before you build',['The text is too large to fit in the prompt','The answers are in documents, not in a database','Someone owns the documents and keeps them current','You know how long people will wait','You know what a wrong answer costs'])}
{ck('The basics',['Tables and headings survive extraction','Each chunk makes sense when read alone','Every chunk has a source, date and access rights','Keyword and embedding search run together','A reranker picks the final passages','The prompt allows “I could not find this”'])}
{ck('Testing',['At least 50 real questions with known answers','Some questions that cannot be answered','Search is scored separately from the answer','A person has checked the model judge'])}
</div><div>
{ck('Choosing an architecture',['The most common failure has a name','The architecture addresses that failure','Only one thing changes at a time','It is compared with hybrid search plus reranking','Time and cost are compared, not just quality','It can be switched off with a setting'])}
{ck('Before release',['Access rights are applied inside the search','Hostile text in a document has been tested','Loops have limits on steps, time and cost','Every answer shows its sources','Any answer can be replayed from the logs'])}
{ck('Every month',['Read 20 wrong answers and name the causes','Add new failures to the test set','Check the age of the index','Try switching off one extra step'])}
</div></div>
<div class="call"><b>Our main failure is:</b><div class="card"><span>What goes wrong</span><span>Architecture to try</span><span>We keep it if</span></div></div>""",'Checklist')

# ---------- 21 sources
ax='https://arxiv.org/abs/'
src=[('P. Lewis and others, Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, 2020. The paper that named RAG.',ax+'2005.11401'),
('Anthropic, Introducing Contextual Retrieval, September 2024. A vendor describing its own method.','https://www.anthropic.com/news/contextual-retrieval'),
('R. Anantha and others, Open-Domain Question Answering Goes Conversational via Question Rewriting, 2020.',ax+'2010.04898'),
('L. Gao and others, Precise Zero-Shot Dense Retrieval without Relevance Labels (HyDE), 2022.',ax+'2212.10496'),
('X. Wang and others, Searching for Best Practices in Retrieval-Augmented Generation, 2024.',ax+'2407.01219'),
('Z. Rackauckas, RAG-Fusion: a New Take on Retrieval-Augmented Generation, 2024. One company’s test, judged by hand.',ax+'2402.03367'),
('L. Medrano and others, Scaling Retrieval Augmented Generation with RAG Fusion, Dell Technologies, March 2026.',ax+'2603.02153'),
('S. Jeong and others, Adaptive-RAG, 2024.',ax+'2403.14403'),
('S. Yan and others, Corrective Retrieval Augmented Generation, 2024.',ax+'2401.15884'),
('A. Asai and others, Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection, 2023.',ax+'2310.11511'),
('D. Edge and others, From Local to Global: A Graph RAG Approach to Query-Focused Summarization, Microsoft, 2024.',ax+'2404.16130'),
('H. Han and others, RAG vs. GraphRAG: A Systematic Evaluation and Key Insights, KDD 2026.',ax+'2502.11371'),
('D. Fan and others, Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems, 2026.',ax+'2604.09666'),
('S. Yao and others, ReAct: Synergizing Reasoning and Acting in Language Models, 2022. Background for section 9.',ax+'2210.03629'),
('P. Ferrazzi and others, Is Agentic RAG worth it? An experimental comparison of RAG approaches, 2026.',ax+'2601.07711'),
('A. Singh and others, Agentic Retrieval-Augmented Generation: A Survey, 2025. Background for section 9.',ax+'2501.09136'),
('N. Liu and others, Lost in the Middle: How Language Models Use Long Contexts, 2023.',ax+'2307.03172'),
('S. Es and others, Ragas: Automated Evaluation of Retrieval Augmented Generation, 2023.',ax+'2309.15217')]
page(f"""<h1 class="plain" id="src">Sources</h1><ol class="src">"""+''.join(f'<li>{t}<br><a href="{u}">{u.replace("https://","").replace("www.","")}</a></li>' for t,u in src)+"""</ol>
<p class="small">Sources were consulted in December 2026: the relevant sections of most, and only the abstracts of 14 and 16 to 18. Most are preprints. Most of the figures for a single architecture come from the people who proposed it, and many use models that have since been replaced. Treat them as evidence that an idea can work, not as a forecast for your system. Results from different papers use different tests, so do not compare numbers across pages.</p>
<p class="small">The grouping into four places, the side-by-side ratings, the starting values, the build order and the checklists are this playbook’s recommendations, not findings from these sources. The pseudocode is illustrative and has not been run. This playbook was written with the help of Anthropic’s Claude.</p>
<p class="small"><b>Not affiliated.</b> This is an independent project. It is not affiliated with, sponsored by or endorsed by any organization or project named in it. Names and trademarks belong to their owners.</p>""",'Sources')

CSS=f'''
@page{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box}}
body{{margin:0;font:14px/1.5 "Source Sans 3",sans-serif;color:{INK};-webkit-print-color-adjust:exact}}
.page{{width:794px;height:1122.5px;position:relative;overflow:hidden;break-after:page;background:#fff}}.page:last-child{{break-after:auto}}
.body{{position:absolute;left:60px;right:60px;top:56px;height:1000px}}
footer{{position:absolute;left:60px;right:60px;bottom:28px;display:grid;grid-template-columns:1fr 1fr 1fr;font-size:11.3px;color:{MUT}}}footer span:nth-child(2){{text-align:center}}footer span:last-child{{text-align:right;font-weight:600;color:{INK}}}
h1,h2{{font-family:Archivo,sans-serif;text-wrap:balance}}h1{{font-size:31px;line-height:1.12;font-weight:700;letter-spacing:-.015em;margin:0 0 12px}}
h2{{font-size:16.5px;line-height:1.25;font-weight:650;margin:16px 0 5px}}h2.first{{margin-top:0}}
p{{margin:0 0 9px;text-wrap:pretty}}.lead{{font-size:17px;line-height:1.42;color:#333d50;margin-bottom:13px}}
ul,ol{{margin:0 0 9px;padding-left:18px}}li{{margin-bottom:4px}}sup{{font-size:9px;line-height:0;color:{MUT};margin-left:1px}}
.small,.cap{{font-size:11.6px;line-height:1.42;color:{MUT}}}
figure{{margin:14px 0 13px}}.ft{{font-weight:700;font-size:13.4px;margin-bottom:9px}}.cap{{margin-top:6px}}svg{{display:block;font-family:"Source Sans 3"}}
.fo{{display:flex;align-items:center;justify-content:center;text-align:center;font-size:11.5px;line-height:1.2;color:{INK}}}.fo.b{{font-weight:600;font-size:12px}}.fo.l{{justify-content:flex-start;text-align:left;font-size:12.4px;padding:0 6px}}
table{{border-collapse:collapse;width:100%;table-layout:fixed;font-size:12.6px;line-height:1.36;margin:8px 0 12px}}
thead th{{text-align:left;font-weight:700;vertical-align:bottom;border-bottom:1.6px solid {INK};padding:4px 10px 5px 0}}
tbody th,td{{text-align:left;vertical-align:top;padding:4.6px 10px 4.6px 0;border-bottom:1px solid {LINE}}}tbody th{{font-weight:650}}
.num td,.num thead th:not(:first-child){{text-align:right;font-variant-numeric:tabular-nums}}.num tbody th{{font-weight:400}}
.raci td,.raci thead th:not(:first-child){{text-align:center;padding-right:0}}
.chip{{display:inline-block;font-size:11px;line-height:1;padding:4px 7px;border-radius:4px;border:1px solid {HU};background:#fff}}.chip.h{{background:{HU};color:#fff;font-weight:700}}.chip.g{{background:{AG};border-color:{AG};color:#fff;font-weight:600}}.chip.c{{border-color:transparent;color:{MUT};padding:4px 0}}
.call{{background:{SOFT};border-radius:6px;padding:11px 15px;margin:13px 0}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:0 30px}}
pre{{font:11px/1.45 "JetBrains Mono",monospace;background:{SOFT};border-radius:6px;padding:11px 13px;margin:0 0 8px;white-space:pre}}
.key{{display:flex;gap:18px;margin:4px 0 8px;font-weight:600}}.key i{{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:7px;vertical-align:-1px}}
.rules li{{margin-bottom:7px}}.rules li::marker{{font-weight:700}}
nav a{{display:flex;justify-content:space-between;color:{INK};text-decoration:none;padding:5px 0;border-bottom:1px solid {LINE}}}nav a span:last-child{{font-variant-numeric:tabular-nums;color:{MUT}}}
.ck{{list-style:none;padding:0}}.ck li{{padding-left:22px;position:relative}}.ck li::before{{content:"";position:absolute;left:0;top:4px;width:11px;height:11px;border:1.4px solid {INK};border-radius:2px}}
.src{{font-size:12px;line-height:1.4}}.src a{{color:{AG};text-decoration:none}}
.cover{{background:{AG};color:#fff}}.cover svg{{position:absolute;inset:0}}.ct{{position:absolute;left:60px;top:72px;width:660px}}.ct h1{{font-size:74px;line-height:.96;letter-spacing:-.035em;font-weight:750;margin-bottom:22px}}.ct p{{font-size:21px;line-height:1.35;max-width:520px}}
.cb{{position:absolute;left:60px;right:60px;bottom:44px;display:flex;gap:26px;font-size:14px;align-items:center}}.cb .r{{margin-left:auto}}.cb .d{{display:inline-block;width:11px;height:11px;background:{HU};transform:rotate(45deg);margin-right:9px}}.cb .o{{display:inline-block;width:12px;height:12px;border:3px solid #fff;border-radius:50%;margin-right:8px;vertical-align:-1px}}
'''
CSS+=f'''.fo.w{{color:#fff}}.fo.m,b.m{{font-family:"JetBrains Mono",monospace;font-size:11.5px}}code{{font:.88em "JetBrains Mono",monospace}}pre,code,.fo.m,b.m{{font-variant-ligatures:none}}pre i{{font-style:normal;color:{MUT}}}.code{{font-size:10.6px;line-height:1.42}}'''
CSS+=f'''.fo.s{{font-size:11.6px;line-height:1.25}}.n{{font-weight:400;font-size:11.6px;color:{MUT}}}.plain tbody th{{font-weight:400}}
.stat{{display:grid;grid-template-columns:1fr 1fr;gap:0 30px;margin:4px 0 12px}}.stat div{{display:flex;gap:16px;align-items:center}}.stat b{{font:700 46px/1 Archivo;color:{AG};letter-spacing:-.03em}}
.cases{{font-size:12.4px}}.run{{font-size:11.7px;line-height:1.33}}.run td,.run tbody th{{padding-right:12px}}.tight a{{padding:3.6px 0;font-size:13.2px}}h2+.ck li{{margin-bottom:3px}}
.cb .b{{display:inline-block;width:5px;height:15px;background:#fff;margin-right:10px;vertical-align:-2px}}
.card{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px 18px;margin-top:10px}}.card span{{border-bottom:1.2px solid {S1};padding-bottom:20px;font-size:12px;color:{MUT}}}a{{color:{AG}}}'''
CSS+=f""".kick{{font:650 12.5px Archivo;color:{AG};margin-bottom:4px}}.wrap{{flex-wrap:wrap;gap:6px 16px}}.wide{{grid-template-columns:1.25fr 1fr}}.two h2:first-child{{margin-top:4px}}.key i{{border-radius:3px}}
.cmp{{font-size:12.2px}}.cmp td,.cmp tbody th{{padding-top:5px;padding-bottom:5px}}.tight h2{{margin-top:9px}}.tight h2:first-child{{margin-top:12px}}.tight a{{padding:2.1px 0;font-size:13px}}
.arch h1{{margin-bottom:9px}}.arch .lead{{margin-bottom:10px}}.arch figure{{margin:10px 0 9px}}.arch li{{margin-bottom:2px}}.arch h2{{margin:10px 0 3px}}.arch td,.arch tbody th{{padding-top:3.6px;padding-bottom:3.6px}}.arch table{{margin:5px 0 0}}.arch .cap{{margin-top:4px}}.arch p{{margin-bottom:4px}}.arch pre{{margin:0}}.arch ul,.arch ol{{margin-bottom:4px}}.arch .ft{{margin-bottom:7px}}
.cb .d{{transform:none;border-radius:3px;width:18px}}.two ul{{margin-bottom:4px}}.two li{{margin-bottom:3px}}"""
os.makedirs('build',exist_ok=True)
open('build/playbook.html','w',encoding='utf-8').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The RAG architectures playbook</title><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..800&family=Source+Sans+3:wght@400..700&family=JetBrains+Mono:wght@400;700&display=block" rel="stylesheet"><style>{CSS}</style></head><body>'+''.join(P)+'</body></html>')
