#!/usr/bin/env python3
"""Build deterministic learner content from the two authored source tables."""
import csv, json, pathlib, re, random

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
def read(name, length):
    rows=[x.split('|') for x in (ROOT/'src'/name).read_text().splitlines() if x.strip()]
    assert all(len(x)==length for x in rows), (name,[(i+1,len(x)) for i,x in enumerate(rows) if len(x)!=length])
    return rows

curriculum=read('curriculum.txt',10)
details={r[0]:r for r in read('lessons.tsv',11)}
names=['Your Data, Your Rights','Not All Data Is Equal','Inside the GDPR','When Is Data Processing Lawful?','Taking Control of Your Data','Building Secure Organizations','Hacking Human Trust','When Things Go Wrong','Privacy by Design and Default','Risk, Compliance and Accountability','AI, Algorithms and Your Privacy','Privacy Without Borders']
groups=['FOUNDATIONS','FOUNDATIONS','CORE GDPR','CORE GDPR','CORE GDPR','SECURITY','SECURITY','SECURITY','GOVERNANCE','GOVERNANCE','RESPONSIBLE AI','GLOBAL PRIVACY']
summaries=['Identify personal information and understand why privacy rights matter.','Classify data and reason about risk, including children and sensitive information.','Read the regulation through scope, roles, principles, and accountability.','Distinguish the six lawful bases and document necessity.','Respond to rights requests transparently and appropriately.','Apply the CIA triad, layered controls, and privacy-enhancing techniques.','Recognize manipulation and choose safe, organizational responses.','Assess, document, contain, and respond to personal data breaches.','Embed privacy into product architecture and default settings.','Create records, assessments, vendor reviews, and audit evidence.','Evaluate profiling, fairness, automated decisions and oversight.','Compare CCPA/CPRA, PIPL and GDPR obligations without conflating them.']
maps=[
 [('Privacy','Is the collection and use appropriate?'),('Security','Can people trust the safeguards?'),('Protection','Do rights and obligations govern the full lifecycle?')],
 [('Identify','Is a person identifiable?'),('Classify','Ordinary, sensitive or restricted in context?'),('Assess','What harm is plausible?'),('Protect','Choose controls proportionate to risk.')],
 [('Scope','Arts. 2–3'),('Roles','Art. 4'),('Principles','Art. 5(1)'),('Accountability','Art. 5(2) and 24')],
 [('Consent','Free, specific, informed, unambiguous'),('Contract','Necessary for contract/requested steps'),('Legal duty','Binding legal obligation'),('Vital interests','Protection of life-related interests'),('Public task','Grounded in law'),('Legitimate interests','Purpose, necessity, balancing')],
 [('Informed','Arts. 12–14'),('Access','Art. 15'),('Rectify / erase / restrict','Arts. 16–19'),('Port / object / contest','Arts. 20–22')],
 [('Confidentiality','Only authorized access'),('Integrity','Accurate and unaltered'),('Availability','Accessible when required')],
 [('Recognize','Unusual request or unexpected item'),('Pause','Do not act under pressure'),('Verify','Use an existing trusted channel'),('Report','Follow approved reporting process')],
 [('Awareness','Start incident assessment'),('Contain & assess','Identify facts, risks, data involved'),('Notify if required','Authority: qualified 72h; individuals: high risk'),('Document & improve','Record all breaches and actions')],
 [('Plan','Define purpose and risk'),('Build','Limit data and access by default'),('Test','Check usability, security, rights'),('Maintain','Review retention, controls and changes')],
 [('Inventory','ROPA: what happens?'),('Assess','DPIA: what could harm people?'),('Govern','Roles, contracts and evidence'),('Audit','Find gaps and verify fixes')],
 [('Input','Data, source and lawful purpose'),('Inference','Model and limitations'),('Output','Recommendation or decision'),('Oversight','Review, contest and correct')],
 [('GDPR','EU scope; bases and rights'),('CCPA/CPRA','California; rights and sale/sharing opt-out'),('PIPL','China; grounds and distinct obligations')]]
sources={
 'gdpr':{'name':'GDPR — consolidated text','url':'https://eur-lex.europa.eu/eli/reg/2016/679'},
 'edpb':{'name':'European Data Protection Board guidance','url':'https://www.edpb.europa.eu/'},
 'ccpa':{'name':'CalPrivacy — current law and regulations','url':'https://cppa.ca.gov/regulations/'},
 'caag':{'name':'California Attorney General — CCPA','url':'https://oag.ca.gov/privacy/ccpa'},
 'pipl':{'name':'National People’s Congress — PIPL English reference translation','url':'https://en.npc.gov.cn.cdurl.cn/2021-12/29/c_694559.htm'},
 'coppa':{'name':'FTC — COPPA rule','url':'https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa'},
 'cambridge':{'name':'FTC — Cambridge Analytica settlement','url':'https://www.ftc.gov/news-events/news/press-releases/2019/12/ftc-grants-final-approval-settlement-former-cambridge-analytica-ceo-app-developer-over-allegations'},
 'facebook':{'name':'FTC — Facebook privacy settlement','url':'https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook'},
 'estimate':{'name':'Facebook — April 2018 estimate and data access update','url':'https://about.fb.com/news/2018/04/restricting-data-access/'},
 'aihleg':{'name':'European Commission — AI HLEG definition (2019)','url':'https://digital-strategy.ec.europa.eu/en/library/definition-artificial-intelligence-main-capabilities-and-scientific-disciplines'},
 'aiact':{'name':'EU AI Act — Regulation (EU) 2024/1689','url':'https://eur-lex.europa.eu/eli/reg/2024/1689/oj'},
 'pbd':{'name':'Information and Privacy Commissioner of Ontario','url':'https://www.ipc.on.ca/'},
 'wcag':{'name':'W3C — WCAG 2.2','url':'https://www.w3.org/TR/WCAG22/'}}

def refs(id):
    n=int(id.split('.')[0]); a=['gdpr','edpb']
    if id in ('1.3','11.2'): a+=['cambridge','facebook','estimate']
    if n==12 or id in ('1.4','2.2','2.3','11.3'): a+=['ccpa','caag','pipl']
    if id in ('1.4','2.3'): a+=['coppa']
    if n==9: a+=['pbd']
    if n==11: a+=['aihleg','aiact']
    return a

def q(id,prompt,right,wrong1,wrong2,feedback,lesson):
    opts=[right,wrong1,wrong2]; random.Random(id).shuffle(opts)
    assert len(set(opts))==3, id
    return {'id':id,'lesson':lesson,'prompt':prompt,'options':opts,'answer':opts.index(right),'feedback':feedback}

def card(id,question,answer,lesson): return {'id':id,'front':question,'back':answer,'lesson':lesson}
def parse_card(text):
    a,b=text.split('?',1); return a+'?',b.strip()

lessons=[]; modules=[]; allcards=[]; review=[]
for c in curriculum:
    lid,title,obj,ref,outline,visual,activity,f1,f2,output=c
    _,hook,body,terms,prompt,correct,w1,w2,fb,practice,solution=details[lid]
    terms=[dict(zip(('term','definition'),x.split('~',1))) for x in terms.split(';')]
    assert len(terms)==3 and all(len(t)==2 for t in terms), (lid,terms)
    flash=[card(lid+'-C'+str(i+1), 'Define '+t['term']+'.',t['definition'],lid) for i,t in enumerate(terms)]
    for idx,text in enumerate((f1,f2),4):
        front,back=parse_card(text); flash.append(card(lid+'-C'+str(idx),front,back or solution,lid))
    quiz=[]
    for i,t in enumerate(terms[:2]):
        wrong=[x['term'] for x in terms if x is not t]
        quiz.append(q(lid+f'-Q{i+1}',f"In lesson {lid}, which concept matches this description? {t['definition']}.",t['term'],*wrong,f"{t['term']}: {t['definition']}.",lid))
    quiz.append(q(lid+'-Q3',prompt,correct,w1,w2,fb,lid))
    # Three reverse-direction review prompts per lesson; select ten across module.
    rq=[]
    for i,t in enumerate(terms):
        wrong=[x['definition'] for x in terms if x is not t]
        rq.append(q(lid+f'-R{i+1}',f"In lesson {lid}, what does {t['term']} mean?",t['definition'],*wrong,f"{t['term']}: {t['definition']}.",lid))
    review.extend(rq); allcards.extend(flash)
    lessons.append({'id':lid,'module':int(lid.split('.')[0]),'title':title,'objective':obj,'reference':ref,'sources':refs(lid),'hook':hook,'body':body,'terms':terms,'outline':outline,'visualBrief':visual,'activity':activity,'practice':practice,'solution':solution,'deliverable':output,'quiz':quiz,'flashcards':flash})

final=[]
for i,r in enumerate(read('final.tsv',6),1):
    m,p,a,b,c,why=r; final.append(q(f'F{i:02}',p,a,b,c,why,f'M{int(m):02}'))
for m,name in enumerate(names,1):
    local=[l for l in lessons if l['module']==m]; rs=[x for x in review if x['lesson'].startswith(str(m)+'.')]
    # Preserve exposure to all four lessons; two retained reverse cards from each of first two and three from final two.
    rs=[x for i,x in enumerate(rs) if i not in [2,5]]
    modules.append({'id':m,'title':name,'group':groups[m-1],'summary':summaries[m-1],'visual':[{'label':a,'description':b} for a,b in maps[m-1]],'lessons':[x['id'] for x in local],'review':rs})

capstone=[
 ('Data inventory','Map registration, health records, analytics, support, advertising and vendors. Identify purpose, data, source, recipients, locations and retention.','activity,purpose,data categories,people,source,recipient,location,retention,owner'),
 ('Classification matrix','Classify records and choose appropriate controls, documenting context and risk.','asset,classification,risk rationale,access,storage,sharing,retention'),
 ('Lawful basis register','Assess GDPR Article 6 grounds and Article 9 conditions separately; record unresolved questions.','activity,purpose,basis,necessity,article 9 condition,owner,evidence'),
 ('Privacy notice','Draft an accessible, layered notice with controller contact, purposes, bases, recipients, transfers, retention and rights.','section,required information,draft,verification'),
 ('ROPA','Complete a controller record including the applicable Article 30 details.','activity,controller contact,purpose,subject categories,data categories,recipients,transfers,erasure time limits,security measures'),
 ('DPIA','Assess the experimental AI recommendation feature before launch. Describe risks to individuals, mitigations, residual risk and consultation decision.','purpose,description,necessity,proportionality,risk,likelihood,severity,mitigation,residual risk,consultation'),
 ('DSAR workflow','Design access request intake, verification, search, review, response and logging. Address other rights when relevant.','step,owner,input,decision,timing,output,evidence'),
 ('Incident report','Investigate the accidental contact-list disclosure; record facts, awareness, categories, risks, measures and notification decisions.','fact,known or unknown,awareness time,risk,containment,notification rationale,remediation'),
 ('AI governance assessment','Assess model purpose, inputs, limitations, fairness, automated effects, human oversight and contestability.','system,purpose,inputs,decision effect,automation,risks,legal question,safeguard,evidence'),
 ('International compliance matrix','Compare EU, California and China scope, lawful handling, rights, transfer and incident duties. Flag uncertainty.','jurisdiction,applicability,processing grounds,rights,sensitive data,transfers,incidents,open question'),
 ('Remediation roadmap','Prioritize high-impact findings, assign owners, schedule actions and define verification evidence.','finding,risk,priority,action,owner,target,evidence,status')]
cap=[]
(DOCS/'resources').mkdir(exist_ok=True); (DOCS/'read').mkdir(exist_ok=True)
for i,(title,brief,cols) in enumerate(capstone,1):
    filename=f'capstone-{i:02}-{re.sub(r"[^a-z0-9]+","-",title.lower()).strip("-")}.csv'
    with (DOCS/'resources'/filename).open('w') as f: csv.writer(f).writerow(cols.split(','))
    cap.append({'id':i,'title':title,'brief':brief,'file':'resources/'+filename})

for l in lessons:
    md=f"# {l['id']} {l['title']}\n\n**Outcome:** {l['objective']}\n\n{l['hook']}\n\n{l['body']}\n\n## Key concepts\n"
    md+='\n'.join(f"- **{t['term']}**: {t['definition']}" for t in l['terms'])
    md+=f"\n\n## Apply\n\n{l['practice']}\n\n**Example response:** {l['solution']}\n\n**Deliverable:** {l['deliverable']}\n\n## Knowledge checks\n"
    for item in l['quiz']:
        md+=f"\n**{item['prompt']}**\n"+'\n'.join(f"- {a}" for a in item['options'])+f"\n\nAnswer: {item['options'][item['answer']]}. {item['feedback']}\n"
    md+=f"\n## References\n\n{l['reference']}\n"+'\n'.join(f"- [{sources[s]['name']}]({sources[s]['url']})" for s in l['sources'])+'\n\nEducational draft; confirm current law before applying to a real situation.\n'
    (DOCS/'read'/f"{l['id']}.md").write_text(md)

data={'title':'PrivacyLab: Data Protection & Governance Academy','version':'0.10.0','modules':modules,'lessons':lessons,'flashcards':allcards,'final':final,'sources':sources,'capstone':cap}
assert len(lessons)==48 and len(modules)==12 and len(allcards)==240 and len(final)==60
assert sum(len(x['quiz']) for x in lessons)==144 and sum(len(x['review']) for x in modules)==120
assert all(l['id'] in details for l in lessons)
(DOCS/'assets'/'course.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
(DOCS/'assets'/'course.js').write_text('window.PRIVACYLAB = '+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
print('Built 48 lessons, 240 cards, 144 lesson checks, 120 review prompts, 60 final items, 11 capstone CSVs.')
