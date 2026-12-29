'use strict';
// Deterministic DOM-substitute smoke tests. Real browser/assistive-tech QA remains a release gate.
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.join(__dirname,'..','docs','assets');
const persisted=new Map;
function storage(map){return {getItem:k=>map.get(k)??null,setItem:(k,v)=>map.set(k,String(v)),removeItem:k=>map.delete(k)}}
function harness(lang,hash='#home',restore=null){
  const lookup=new Map, events={};let main;
  class E {
    constructor(id){this.id=id;this._html='';this.textContent='';this.value='';this.options=[];this.dataset={};this.attributes={};this.classList={toggle:()=>true,remove:()=>{}};this.buttons={}}
    set innerHTML(html){this._html=html;this.buttons={};for(const m of html.matchAll(/\bid="([^"]+)"/g)){const e=new E(m[1]);lookup.set('#'+m[1],e)}
      for(const m of html.matchAll(/<select id="([^"]+)">([\s\S]*?)<\/select>/g)){
        const e=get('#'+m[1]);e.options=[...m[2].matchAll(/<option value="([^"]+)"([^>]*)>/g)].map(x=>({value:x[1],selected:x[2].includes('selected')}));e.value=(e.options.find(o=>o.selected)||e.options[0])?.value||'';
      }
    }
    get innerHTML(){return this._html}
    get merged(){return this._html}
    focus(){}
    setAttribute(a,b){this.attributes[a]=String(b)}
    querySelector(s){if(s==='h1'){const m=this._html.match(/<h1>(.*?)<\/h1>/);return m?{textContent:m[1]}:null}if(s.startsWith('[data-'))return this.querySelectorAll(s)[0]||null;return get(s)}
    querySelectorAll(s){const a=s.match(/^\[data-([a-z]+)\]$/);if(!a)return[];const k=a[1];if(this.buttons[k])return this.buttons[k];
      return this.buttons[k]=[...this._html.matchAll(new RegExp('data-'+k+'="([^"]+)"','g'))].map(m=>{const e=new E(k);e.dataset[k]=m[1];return e});
    }
    addEventListener(k,fn){this['on'+k]=fn}
  }
  function get(s){if(!lookup.has(s))lookup.set(s,new E(s));return lookup.get(s)}
  main=get('#main');
  const document={querySelector:get,querySelectorAll:s=>main.querySelectorAll(s),title:''};
  const location={hash};const window={addEventListener:(k,cb)=>events[k]=cb,scrollTo:()=>{},confirm:()=>true,PRIVACYLAB_RESTORE_VIEW:restore};
  const context=vm.createContext({document,window,location,localStorage:storage(persisted),console,Date});
  vm.runInContext(fs.readFileSync(path.join(root,lang==='es'?'course.es.js':'course.js'),'utf8'),context);
  vm.runInContext(fs.readFileSync(path.join(root,lang==='es'?'app.es.js':'app.js'),'utf8'),context);
  return {get,main,window,data:window.PRIVACYLAB,nav(hash){location.hash=hash;events.hashchange()},document};
}
for(const lang of ['en','es']){
  const h=harness(lang);
  assert.match(h.main.innerHTML,lang==='es'?/Lleva la privacidad de datos a la práctica/:/Make data privacy practical/);
  let lessons=0,reviews=0,cases=0;
  for(const l of h.data.lessons){
    h.nav('#lesson/'+l.id);
    assert(h.main.innerHTML.includes(l.title.replace(/&/g,'&amp;').replace(/'/g,'&#39;'))||h.main.innerHTML.includes(l.title.split(' ')[0]),l.id);
    assert(h.main.innerHTML.includes(lang==='es'?'Comprobación de conocimientos':'Knowledge check'));
    assert.equal(h.get('#lesson-quiz').querySelectorAll('[data-answer]').length,3);
    assert(h.main.innerHTML.includes('read/'+(lang==='es'?'es/':'')+l.id+'.md'));
    lessons++;
  }
  for(const m of h.data.modules){h.nav('#module/'+m.id);assert(h.main.innerHTML.includes('#lesson/'+m.lessons[0]));h.nav('#review/'+m.id);assert.equal(h.get('#review-quiz').querySelectorAll('[data-answer]').length,3);reviews++;h.nav('#case/'+m.id);assert.equal(h.get('#case-quiz').querySelectorAll('[data-answer]').length,3);cases++}
  h.nav('#exam');const q=h.get('#final-quiz');for(const item of h.data.final){q.querySelectorAll('[data-answer]')[item.answer].onclick();assert(q.innerHTML.includes(lang==='es'?'Correcto.':'Correct.'));h.get('#next-question').onclick()}
  assert(q.innerHTML.includes('60/60'));
  h.nav('#labs');assert(h.main.innerHTML.includes('#lab/transform'));
  for(const lab of ['basis','rights','breach','dpia']){h.nav('#lab/'+lab);assert(h.get('#lab-quiz').querySelectorAll('[data-answer]').length>=3)}
  h.nav('#lab/transform');const modes=h.main.querySelectorAll('[data-mode]');modes[1].onclick();assert(h.get('#data-view').innerHTML.includes('C-001'));modes[2].onclick();assert(h.get('#data-view').innerHTML.includes('20–29'));assert.equal(h.window.PRIVACYLAB_SWITCH_VIEW().mode,'agg');
  h.nav('#articles');h.get('#article-search').value=lang==='es'?'violacion':'breach';h.get('#article-search').oninput();assert(h.get('#article-list').innerHTML.includes('33'));
  h.nav('#capstone');assert.equal(h.main.querySelectorAll('[data-cap]').length,11);const cap=h.main.querySelectorAll('[data-cap]')[0];cap.checked=true;cap.onchange();assert(h.get('#cap-progress').textContent.startsWith('1/11'));
  h.nav('#cards/12');assert(h.get('#flash-area').innerHTML.includes('1 / 20'));h.get('#reveal-card').onclick();assert.equal(h.get('#flash-area').querySelectorAll('[data-rating]').length,4);
  h.get('#flash-area').querySelectorAll('[data-rating]')[2].onclick();assert(h.get('#flash-area').innerHTML.includes('2 / 20'));
  console.log('PASS',lang,lessons,'lessons',reviews,'reviews',cases,'cases, complete final bank, labs, cards, articles, capstone');
}
// Switch from English to Spanish, preserving completion and in-flight quiz and flashcard position.
persisted.clear();let a=harness('en','#lesson/1.1');a.get('#mark-lesson').onclick();let quiz=a.get('#lesson-quiz');
quiz.querySelectorAll('[data-answer]')[a.data.lessons[0].quiz[0].answer].onclick();a.get('#next-question').onclick();
const view=a.window.PRIVACYLAB_SWITCH_VIEW();
let b=harness('es','#lesson/1.1',JSON.parse(JSON.stringify(view)));assert.match(b.get('#sidebar-count').textContent,/1\/48/);assert(b.get('#lesson-quiz').innerHTML.includes('Pregunta 2 de 3'));assert(b.get('#lesson-quiz').innerHTML.includes('1 acierto'));
b.nav('#cards/4');b.get('#reveal-card').onclick();const cardView=b.window.PRIVACYLAB_SWITCH_VIEW();let c=harness('en','#cards/4',JSON.parse(JSON.stringify(cardView)));assert(c.get('#flash-area').innerHTML.includes('Answer'));assert.equal(c.window.PRIVACYLAB_SWITCH_VIEW().card,cardView.card);assert(c.window.PRIVACYLAB_SWITCH_VIEW().flipped);
console.log('PASS cross-language completion, active quiz position/score, and revealed flashcard identity.');
async function testBoot(){
  const elements=new Map, local=new Map, session=new Map, inserted=[];
  function element(s){if(!elements.has(s))elements.set(s,{dataset:{},setAttribute(k,v){this[k]=v},textContent:''});return elements.get(s)}
  const buttons=['en','es'].map(lang=>({...element(lang),dataset:{lang},setAttribute(k,v){this[k]=v}}));
  const document={documentElement:{},querySelector:element,querySelectorAll:()=>buttons,createElement:()=>({}),head:{append(el){inserted.push(el.src);el.onload()}}};
  const location={href:'https://example.test/privacylab/#lesson/1.1',hash:'#lesson/1.1'};
  const window={PRIVACYLAB_SWITCH_VIEW:()=>({kind:'quiz',index:1})};
  let ctx=vm.createContext({URL,document,location,window,localStorage:storage(local),sessionStorage:storage(session)});
  vm.runInContext(fs.readFileSync(path.join(root,'boot.js'),'utf8'),ctx);
  await new Promise(resolve=>setImmediate(resolve));
  assert.deepEqual(inserted,['assets/course.js','assets/app.js']);
  buttons[1].onclick();
  assert.equal(location.href,'https://example.test/privacylab/?lang=es#lesson/1.1');assert.equal(local.get('privacylab-language'),'es');
  assert.equal(JSON.parse(session.get('privacylab-language-switch')).view.index,1);
  inserted.length=0;
  ctx=vm.createContext({URL,document,location,window,localStorage:storage(local),sessionStorage:storage(session)});
  vm.runInContext(fs.readFileSync(path.join(root,'boot.js'),'utf8'),ctx);
  await new Promise(resolve=>setImmediate(resolve));
  assert.deepEqual(inserted,['assets/course.es.js','assets/app.es.js']);
  assert.equal(document.documentElement.lang,'es-419');
  assert.equal(window.PRIVACYLAB_RESTORE_VIEW.index,1);
  assert.equal(session.size,0);
  console.log('PASS language switch URL, storage, localized assets, document language and restored session view.');
}
testBoot().catch(err=>{console.error(err);process.exitCode=1});
