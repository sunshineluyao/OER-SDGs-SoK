'use strict';
const atlas=window.OER_ATLAS;
const id=s=>document.getElementById(s);
function el(tag,content,cls){const n=document.createElement(tag);if(content!==undefined)n.textContent=content;if(cls)n.className=cls;return n}
function link(text,url){const a=el('a',text);a.href=url;return a}
function labeledParagraph(label, body) {
  const paragraph = el('p');
  paragraph.append(el('strong', label + '. '), document.createTextNode(body));
  return paragraph;
}
function options(select,rows){for(const [i,r] of rows.entries()){const o=el('option',r);o.value=String(i);select.append(o)}}
function sources(record){const block=el('div',undefined,'sources');const keys=record.source_keys.split(' | ');record.source_urls.split(' | ').forEach((url,i)=>block.append(link(atlas.references[keys[i]]?.venue || keys[i],url)));return block}
const groups=['Media','Discipline','Jurisdiction'].map(axis=>atlas.taxonomy.filter(row=>row.axis===axis));
const selects=groups.map((group,n)=>{const label=el('label',['Media component','Disciplinary setting','Legal setting'][n]);const select=el('select');select.id='axis-'+n;options(select,group.map(x=>x.category));select.addEventListener('change',render);label.append(select);id('selects').append(label);return select});
function render(){const a=selects.map((v,i)=>groups[i][Number(v.value)]);id('cards').replaceChildren();for(const r of a){const d=el('article',undefined,'card');const img=el('img');img.src='icons/'+r.icon+'.svg';img.alt='';d.append(img,el('h3',r.category),el('p',r.instrument_or_component),...(r.scope?[el('p',r.scope)]:[]),labeledParagraph('Reuse decision',r.decision),sources(r));id('cards').append(d)}
const v=atlas.venues.find(x=>x.media===a[0].category);const box=el('article',undefined,'venue');box.append(el('p','Documented practice · '+v.discipline,'eyebrow'),el('h3',v.venue_and_region),el('p',v.practice),sources(v));id('practice').replaceChildren(box);window.dispatchEvent(new Event('atlaschange'))}
for(const row of atlas.questions){const block=el('article',undefined,'question');block.append(el('h3',row.question),labeledParagraph('Method',row.method_and_evidence),labeledParagraph('Finding',row.result));id('rq').append(block)}
const ul=el('ol');for(const r of atlas.agenda){const li=el('li');li.append(el('strong',r.priority+'. '),document.createTextNode(r.open_question+' '+r.proposed_method+'.'));ul.append(li)}id('agenda').append(ul);
const lab=id('lab-select');options(lab,atlas.lab.map(x=>x.title));function showLab(){const r=atlas.lab[+lab.value];const b=el('article',undefined,'lab');b.append(el('p',r.topic,'eyebrow'),el('h3',r.title),el('p',r.author),el('p',r.proposed_observation),link('Publisher page',r.publisher_url),link('Registry for this title','https://api.crossref.org/works/'+r.registered_doi_for_this_title),el('p','Publisher displays '+r.publisher_displayed_doi+' · Registered for this title '+r.registered_doi_for_this_title,r.agreement==='matches'?'':'warning'));id('lab-result').replaceChildren(b)}lab.addEventListener('change',showLab);showLab();
const other=el('ul',undefined,'partners');for(const r of atlas.partners.filter(x=>!atlas.lab.some(y=>y.source_key===x.source_key))){const li=el('li');li.append(link(r.relationship,r.url),document.createTextNode(' — '+r.contribution));other.append(li)}id('partners').append(other);
for(const r of atlas.standards){const li=el('li');li.append(link(r.title,r.url),document.createTextNode(' — '+r.role));id('standards').append(li)}
for(const r of atlas.shots)id('transcript').append(el('li',r));
for(const button of document.querySelectorAll('.toolbar button'))button.addEventListener('click',()=>{for(const b of document.querySelectorAll('.toolbar button')){const active=b===button;b.setAttribute('aria-pressed',String(active));id(b.dataset.tab).hidden=!active}if(button.dataset.tab!=='film')document.querySelector('video').pause()});
render();
