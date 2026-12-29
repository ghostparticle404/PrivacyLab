#!/usr/bin/env python3
"""Generate the Spanish edition while preserving the English content and stable IDs."""
import copy, csv, json, pathlib, re
ROOT=pathlib.Path(__file__).resolve().parents[1]
DOCS=ROOT/'docs'
EN=json.loads((DOCS/'assets/course.json').read_text())
D=copy.deepcopy(EN)
D.update(title='PrivacyLab: Academia de Protección y Gobernanza de Datos',version='0.10.0',language='es-419')
def rows(name,n):
    r=[x.split('|') for x in (ROOT/'src'/name).read_text().splitlines() if x.strip()]
    assert all(len(x)==n for x in r),name
    return r
def question(en, prompt, choices, feedback, en_choices=None):
    # Keep the English option ordering, including its correct index, for shared scores.
    order=en_choices or [en['options'][en['answer']]]+[x for x in en['options'] if x!=en['options'][en['answer']]]
    assert set(order)==set(en['options']),en['id']
    o=dict(zip(order,choices))
    return {**en,'prompt':prompt,'options':[o[x] for x in en['options']],'feedback':feedback}
def ref(s):
    for a,b in [('GDPR','RGPD'),('Recitals','Considerandos'),('Recital','Considerando'),('FTC Cambridge Analytica case','caso Cambridge Analytica (FTC)'),('Cambridge Analytica case','caso Cambridge Analytica'),('security awareness practice','prácticas de concientización sobre seguridad'),('security practice','prácticas de seguridad'),('incident practice','prácticas de incidentes'),('PbD framework (not statutory 7-part list)','marco PbD (no lista legal literal de siete principios)'),('AI HLEG 2019 definition','definición AI HLEG de 2019'),('EU AI Act context','contexto del Reglamento de IA de la UE'),('EU AI Act','Reglamento de IA de la UE'),('CPPA regulations','regulaciones de CPPA'),('current implementing rules','normas de implementación vigentes'),('regulator guidance','orientación de autoridades')]:
        s=s.replace(a,b)
    return s
original={x[0]:x for x in rows('lessons.tsv',11)}
localized={x[0]:x for x in rows('es-lessons.tsv',19)}
assert len(localized)==48
allcards=[]
for el,l in zip(EN['lessons'],D['lessons']):
    lid=l['id']
    _,title,obj,hook,body,terms,prompt,a,b,c,fb,practice,solution,deliverable,f4,f5,outline,visual,activity=localized[lid]
    terms=[dict(zip(('term','definition'),v.split('~',1))) for v in terms.split(';')]
    assert len(terms)==3
    l.update(title=title,objective=obj,reference=ref(l['reference']),hook=hook,body=body,terms=terms,practice=practice,solution=solution,deliverable=deliverable,outline=outline,visualBrief=visual,activity=activity)
    for i in range(2):
        et=el['terms'][i]; t=terms[i]
        q=el['quiz'][i]
        l['quiz'][i]=question(q,f"En la lección {lid}, ¿qué concepto corresponde a esta descripción? {t['definition']}.",[x['term'] for x in terms],f"{t['term']}: {t['definition']}.",[x['term'] for x in el['terms']])
    l['quiz'][2]=question(el['quiz'][2],prompt,[a,b,c],fb,original[lid][5:8])
    for i,t in enumerate(terms):
        l['flashcards'][i].update(front=f"Define: {t['term']}.",back=t['definition'])
    for i,s in enumerate((f4,f5),3):
        front,back=s.split('?',1)
        l['flashcards'][i].update(front=front+'?',back=back.strip())
    allcards.extend(l['flashcards'])
D['flashcards']=allcards
es_by_id={l['id']:l for l in D['lessons']}
en_by_id={l['id']:l for l in EN['lessons']}
modules=[
('Tus datos, tus derechos','FUNDAMENTOS','Identifica información personal y comprende por qué importan los derechos de privacidad.','Privacidad~¿Son apropiados la recopilación y el uso?;Seguridad~¿Pueden las personas confiar en las medidas?;Protección~¿Se aplican derechos y obligaciones a todo el ciclo?'),
('No todos los datos son iguales','FUNDAMENTOS','Clasifica datos y analiza riesgos, incluidos menores e información sensible.','Identificar~¿Se puede identificar a una persona?;Clasificar~¿Ordinario, sensible o restringido según contexto?;Evaluar~¿Qué daño es plausible?;Proteger~Elige controles proporcionales al riesgo.'),
('El RGPD por dentro','RGPD ESENCIAL','Lee el reglamento a través de su ámbito, funciones, principios y responsabilidad.','Ámbito~Arts. 2–3;Funciones~Art. 4;Principios~Art. 5(1);Responsabilidad proactiva~Arts. 5(2) y 24'),
('¿Cuándo es lícito el tratamiento?','RGPD ESENCIAL','Distingue las seis bases jurídicas y documenta la necesidad.','Consentimiento~Libre, específico, informado, inequívoco;Contrato~Necesario para contrato o medidas solicitadas;Obligación legal~Deber jurídico vinculante;Intereses vitales~Protección de intereses relacionados con la vida;Misión pública~Fundamentada en ley;Intereses legítimos~Finalidad, necesidad y ponderación'),
('Toma control de tus datos','RGPD ESENCIAL','Responde a solicitudes de derechos de forma transparente y adecuada.','Información~Arts. 12–14;Acceso~Art. 15;Rectificar / suprimir / limitar~Arts. 16–19;Portar / oponerse / impugnar~Arts. 20–22'),
('Construir organizaciones seguras','SEGURIDAD','Aplica la tríada CIA, controles por capas y técnicas de mejora de privacidad.','Confidencialidad~Solo acceso autorizado;Integridad~Datos exactos y no alterados;Disponibilidad~Accesibles cuando se requieren'),
('La manipulación de la confianza','SEGURIDAD','Reconoce manipulaciones y elige respuestas organizativas seguras.','Reconocer~Solicitud inusual o elemento inesperado;Pausar~No actuar bajo presión;Verificar~Usar un canal confiable conocido;Reportar~Seguir el proceso aprobado'),
('Cuando algo sale mal','SEGURIDAD','Evalúa, documenta, contiene y responde a violaciones de datos personales.','Conocimiento~Inicia evaluación del incidente;Contener y evaluar~Identifica hechos, riesgos y datos;Notificar si procede~Autoridad: 72 h condicionadas, personas: alto riesgo;Documentar y mejorar~Registra todas las violaciones y medidas'),
('Privacidad desde el diseño y por defecto','GOBERNANZA','Integra privacidad en arquitectura del producto y configuraciones predeterminadas.','Planear~Define finalidad y riesgo;Construir~Limita datos y acceso por defecto;Probar~Verifica usabilidad, seguridad y derechos;Mantener~Revisa conservación, medidas y cambios'),
('Riesgo, cumplimiento y responsabilidad','GOBERNANZA','Crea registros, evaluaciones, revisiones de proveedores y evidencia de auditoría.','Inventario~RAT: ¿qué ocurre?;Evaluar~EIPD: ¿qué puede dañar a las personas?;Gobernar~Funciones, contratos y evidencia;Auditar~Detecta brechas y verifica mejoras'),
('IA, algoritmos y tu privacidad','IA RESPONSABLE','Evalúa elaboración de perfiles, equidad, decisiones automatizadas y supervisión.','Entrada~Datos, fuente y finalidad lícita;Inferencia~Modelo y limitaciones;Salida~Recomendación o decisión;Supervisión~Revisar, impugnar y corregir'),
('Privacidad sin fronteras','PRIVACIDAD GLOBAL','Compara obligaciones CCPA/CPRA, PIPL y RGPD sin confundirlas.','RGPD~Ámbito UE, bases y derechos;CCPA/CPRA~California, derechos y exclusión de venta/intercambio;PIPL~China, bases y obligaciones distintas')]
for m,em,(title,group,summary,mapping) in zip(D['modules'],EN['modules'],modules):
    m.update(title=title,group=group,summary=summary,visual=[dict(zip(('label','description'),x.split('~',1))) for x in mapping.split(';')])
    for i,q in enumerate(em['review']):
        lid=q['lesson']; idx=int(q['id'].split('-R')[1])-1
        terms=es_by_id[lid]['terms']; et=en_by_id[lid]['terms']; t=terms[idx]
        m['review'][i]=question(q,f"En la lección {lid}, ¿qué significa {t['term']}?",[x['definition'] for x in terms],f"{t['term']}: {t['definition']}.",[x['definition'] for x in et])
for i,(e,r,orig) in enumerate(zip(EN['final'],rows('es-final.tsv',6),rows('final.tsv',6))):
    mod,p,a,b,c,why=r
    assert mod==orig[0]
    D['final'][i]=question(e,p,[a,b,c],why,orig[2:5])
source_names=['RGPD — texto consolidado','Comité Europeo de Protección de Datos — orientación','CalPrivacy — ley y regulaciones vigentes','Fiscalía General de California — CCPA','Asamblea Popular Nacional — traducción de referencia de PIPL al inglés','FTC — regla COPPA de privacidad infantil en línea','FTC — acuerdo Cambridge Analytica','FTC — acuerdo de privacidad de Facebook','Facebook — estimación de abril de 2018 y actualización de acceso a datos','Comisión Europea — definición AI HLEG (2019)','Reglamento de IA de la UE — Reglamento (UE) 2024/1689','Comisionado de Información y Privacidad de Ontario','W3C — WCAG 2.2']
for key,label in zip(D['sources'],source_names): D['sources'][key]['name']=label
D['sources']['gdpr']['url']='https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32016R0679'
cap=[
('Inventario de datos','Mapea registro, datos de salud, analítica, soporte, publicidad y proveedores. Identifica finalidad, datos, origen, destinatarios, ubicaciones y conservación.','actividad,finalidad,categorías de datos,personas,origen,destinatario,ubicación,conservación,responsable de actividad'),
('Matriz de clasificación','Clasifica registros y elige controles adecuados, documentando contexto y riesgo.','activo,clasificación,justificación de riesgo,acceso,almacenamiento,intercambio,conservación'),
('Registro de bases jurídicas','Evalúa por separado bases del artículo 6 y condiciones del artículo 9; registra dudas pendientes.','actividad,finalidad,base jurídica,necesidad,condición artículo 9,responsable,evidencia'),
('Aviso de privacidad','Redacta aviso accesible por capas con contacto del responsable, fines, bases, destinatarios, transferencias, conservación y derechos.','sección,información requerida,borrador,verificación'),
('RAT (ROPA)','Completa registro del responsable con detalles aplicables del artículo 30.','actividad,contacto responsable,finalidad,categorías de personas,categorías de datos,destinatarios,transferencias,plazos de supresión,medidas de seguridad'),
('EIPD (DPIA)','Evalúa la función experimental de recomendaciones de IA antes del lanzamiento. Describe riesgos a personas, mitigaciones, riesgo residual y decisión de consulta.','finalidad,descripción,necesidad,proporcionalidad,riesgo,probabilidad,gravedad,mitigación,riesgo residual,consulta'),
('Flujo de solicitudes de acceso (DSAR)','Diseña recepción, verificación, búsqueda, revisión, respuesta y registro de solicitudes. Atiende otros derechos según proceda.','paso,responsable,entrada,decisión,plazo,salida,evidencia'),
('Informe de incidentes','Investiga divulgación accidental de contactos; registra hechos, conocimiento, categorías, riesgos, medidas y decisiones de notificación.','hecho,conocido o desconocido,hora de conocimiento,riesgo,contención,justificación de notificación,corrección'),
('Evaluación de gobernanza de IA','Evalúa finalidad, entradas, limitaciones, equidad, efectos automatizados, supervisión humana e impugnación.','sistema,finalidad,entradas,efecto de decisión,automatización,riesgos,cuestión jurídica,garantía,evidencia'),
('Matriz de cumplimiento internacional','Compara UE, California y China en ámbito, tratamiento lícito, derechos, transferencias e incidentes. Señala incertidumbre.','jurisdicción,aplicabilidad,bases de tratamiento,derechos,datos sensibles,transferencias,incidentes,pregunta abierta'),
('Hoja de ruta de corrección','Prioriza hallazgos de alto impacto, asigna responsables, programa acciones y define evidencia de verificación.','hallazgo,riesgo,prioridad,acción,responsable,fecha objetivo,evidencia,estado')]
(DOCS/'resources'/'es').mkdir(exist_ok=True); (DOCS/'read'/'es').mkdir(exist_ok=True)
for c,(title,brief,headers) in zip(D['capstone'],cap):
    file='resources/es/'+pathlib.Path(c['file']).name
    c.update(title=title,brief=brief,file=file)
    with (DOCS/file).open('w',encoding='utf-8-sig',newline='') as f: csv.writer(f).writerow(headers.split(','))
for l in D['lessons']:
    md=f"# {l['id']} {l['title']}\n\n**Objetivo:** {l['objective']}\n\n{l['hook']}\n\n{l['body']}\n\n## Conceptos clave\n"
    md+='\n'.join(f"- **{t['term']}**: {t['definition']}" for t in l['terms'])
    md+=f"\n\n## Aplica\n\n{l['practice']}\n\n**Ejemplo de respuesta:** {l['solution']}\n\n**Entregable:** {l['deliverable']}\n\n## Comprobación de conocimientos\n"
    for q in l['quiz']:
        md+=f"\n**{q['prompt']}**\n"+'\n'.join(f"- {a}" for a in q['options'])+f"\n\nRespuesta: {q['options'][q['answer']]}. {q['feedback']}\n"
    md+=f"\n## Referencias\n\n{l['reference']}\n"+'\n'.join(f"- [{D['sources'][s]['name']}]({D['sources'][s]['url']})" for s in l['sources'])+'\n\nBorrador educativo; confirma las normas vigentes antes de aplicarlas a situaciones reales.\n'
    (DOCS/'read'/'es'/f"{l['id']}.md").write_text(md)
(DOCS/'assets'/'course.es.json').write_text(json.dumps(D,ensure_ascii=False,indent=2)+'\n')
(DOCS/'assets'/'course.es.js').write_text('window.PRIVACYLAB = '+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';\n')
print('Spanish edition generated: 48 lessons, 240 cards, 324 questions, 11 CSV templates.')
