'use strict';
(() => {
  const url=new URL(location.href), key='privacylab-language', switchKey='privacylab-language-switch';
  const valid=lang=>lang==='en'||lang==='es';
  let lang=url.searchParams.get('lang');
  try {
    if (!valid(lang)) lang=localStorage.getItem(key);
    if (!valid(lang)) lang='en';
    localStorage.setItem(key,lang);
  } catch (_) { if(!valid(lang))lang='en'; }
  const spanish=lang==='es';
  document.documentElement.lang=spanish?'es-419':'en';
  const $=s=>document.querySelector(s);
  const shell={
    '.skip':'Ir al contenido principal',
    '.brand small':'Academia de Protección y Gobernanza de Datos',
    'header nav a[href="#home"]':'Curso',
    'header nav a[href="#labs"]':'Laboratorios',
    'header nav a[href="#cards"]':'Tarjetas',
    'header nav a[href="#exam"]':'Repaso final',
    'header nav a[href="#capstone"]':'Proyecto final',
    '#menu':'Lecciones',
    '.sidebar-summary strong':'Tu aprendizaje',
    '#sidebar-count':'0/48 lecciones',
    'label[for="course-search"]':'Buscar lecciones',
    '.subnav a[href="#articles"]':'Explorador de artículos del RGPD',
    '.subnav a[href="#resources"]':'Fuentes y privacidad',
    'footer span':'PrivacyLab · Borrador educativo 0.10',
    'footer a':'Fuentes jurídicas y privacidad'
  };
  if(spanish) {
    for(const [sel,label] of Object.entries(shell)) $(sel).textContent=label;
    $('#course-search').placeholder='Buscar lecciones…';
    $('header nav').setAttribute('aria-label','Navegación principal');
    $('#sidebar').setAttribute('aria-label','Módulos del curso');
    $('#sidebar-progress').setAttribute('aria-label','Lecciones completadas');
    $('#language-switch').setAttribute('aria-label','Idioma del curso');
    $('meta[name="description"]').content='Aprende RGPD, CCPA, PIPL y gobernanza de privacidad con 48 lecciones, ejercicios, evaluaciones y tarjetas.';
  }
  try {
    const raw=sessionStorage.getItem(switchKey);
    sessionStorage.removeItem(switchKey);
    const previous=JSON.parse(raw||'null');
    if(previous?.route===location.hash&&previous?.lang===lang)window.PRIVACYLAB_RESTORE_VIEW=previous.view;
  } catch (_) {}
  for(const control of document.querySelectorAll('[data-lang]')) {
    const selected=control.dataset.lang===lang;
    control.setAttribute('aria-pressed',String(selected));
    control.onclick=()=>{
      if(selected)return;
      try {
        const view=window.PRIVACYLAB_SWITCH_VIEW?.();
        if(view)sessionStorage.setItem(switchKey,JSON.stringify({route:location.hash,lang:control.dataset.lang,view}));
        else sessionStorage.removeItem(switchKey);
        localStorage.setItem(key,control.dataset.lang);
      } catch (_) {}
      // Only query changes; current hash (lesson, tool or review) is preserved.
      const next=new URL(location.href);next.searchParams.set('lang',control.dataset.lang);
      location.href=next.href;
    };
  }
  function script(src) {
    return new Promise((resolve,reject)=>{const el=document.createElement('script');el.src=src;el.onload=resolve;el.onerror=reject;document.head.append(el)});
  }
  script(spanish?'assets/course.es.js':'assets/course.js')
    .then(()=>script(spanish?'assets/app.es.js':'assets/app.js'))
    .catch(()=>{$('#main').textContent=spanish?'No se pudo cargar el curso. Actualiza la página e inténtalo de nuevo.':'The course could not load. Refresh and try again.';});
})();
