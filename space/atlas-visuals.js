/* The three questions use the report's evidence. Map filters describe examples, never prevalence. */
(() => {
  'use strict';
  const data = window.OER_ATLAS;
  const byId = (id) => document.getElementById(id);
  const create = (tag, value, cls) => {
    const node = document.createElement(tag);
    if (value !== undefined) node.textContent = value;
    if (cls) node.className = cls;
    return node;
  };
  const anchor = (label, url) => { const a=create('a',label); a.href=url; return a; };
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  const stages = [
    ['Ecosystem history', 'Qualitative history · Management and organizational history', 'How did institutions and communities come to share publications, software and data across borders?', 'Universities made course materials public. UNESCO later placed OER alongside publications, software and data in its open science policy. The next question asks what it takes to combine different materials in one lesson.', 'notebook'],
    ['Multimedia lifecycle', 'Qualitative comparison · Evidence synthesis, information systems and law', 'How are multimedia OER made and sustained?', 'Eight handoffs link design, rights checks, production, review, teaching and maintenance. The comparison covers 12 types of material, four disciplines and four legal settings. These records show what teams released. The next question asks what evidence would show who benefited.', 'folder'],
    ['Open questions', 'Qualitative coding and descriptive counts · Clinical epidemiology and policy evaluation', 'Who shapes an AI-assisted resource, who sustains it and what can learners later do independently?', 'Six priorities concern successful adaptation, lasting learning, decision-making authority, cultural representation, full costs and reliable signs of quality. The report proposes a study for each.', 'chart']
  ];
  let stageIndex=0;
  function showStage(index) {
    stageIndex=index;
    const [label,method,title,finding,icon]=stages[index];
    byId('story-method').textContent=method; byId('story-name').textContent=title; byId('story-finding').textContent=finding;
    byId('story-icon').setAttribute('href','icons/3d/'+icon+'.svg');
    byId('story-steps').querySelectorAll('button').forEach((b,i)=>b.setAttribute('aria-pressed',String(i===index)));
    byId('story-next').textContent=index===2?'Return to history ↺':'Next question →';
    const subject=document.querySelector('.stage-copy h3');
    if (!reduce.matches && subject.animate) subject.animate([{opacity:.45,transform:'translateY(5px)'},{opacity:1,transform:'translateY(0)'}],{duration:280});
  }
  stages.forEach(([label],i)=>{
    const b=create('button',label); b.type='button'; b.addEventListener('click',()=>showStage(i)); byId('story-steps').append(b);
  });
  byId('story-next').addEventListener('click',()=>showStage((stageIndex+1)%stages.length)); showStage(0);
  document.querySelectorAll('[data-open]').forEach(a=>a.addEventListener('click',()=>document.querySelector('[data-tab="'+a.dataset.open+'"]').click()));
  const media = document.querySelector('#film video');
  data.chapters.forEach((entry,i)=>{
    const b=create('button',entry.chapter); b.type='button';
    b.setAttribute('aria-label','Jump to '+entry.chapter+' at '+entry.start+' seconds');
    b.addEventListener('click',()=>{
      const jump=()=>{media.currentTime=entry.start; media.play().catch(()=>media.focus());};
      if(media.readyState)jump();else{media.addEventListener('loadedmetadata',jump,{once:true});media.load();}
    });
    byId('film-chapters').append(b);
  });
  function markChapter() {
    const t=media.currentTime;
    byId('film-chapters').querySelectorAll('button').forEach((b,i)=>b.setAttribute('aria-pressed',String(t>=data.chapters[i].start && (t<data.chapters[i].end || i===data.chapters.length-1))));
  }
  media.addEventListener('timeupdate',markChapter);markChapter();

  const places=data.geography.places;
  const dimensions={media:data.taxonomy.filter(r=>r.axis==='Media').map(r=>r.category),discipline:data.taxonomy.filter(r=>r.axis==='Discipline').map(r=>r.category),region:[...new Set(places.map(r=>r.region))].sort()};
  const origin={center:[22,6],zoom:2};
  const ui={};let map, pins, current=null, tileLoaded=false;
  const cases=new Map(data.venues.map(v=>[v.media,v]));
  const mediaRows=new Map(data.taxonomy.filter(r=>r.axis==='Media').map(r=>[r.category,r]));
  const pictogram={'Books and chapters':'notebook','Journal articles':'file-text','Datasets and databases':'chart','Images and diagrams':'folder','Video and animation':'computer','Interactive demos':'computer','Public-facing articles':'file-text'};
  for (const [key,values] of Object.entries(dimensions)) {
    const label=create('label',{media:'Media type',discipline:'Discipline',region:'Region'}[key]);const select=create('select');select.id='map-'+key;
    const all=create('option',{media:'All media',discipline:'All disciplines',region:'All regions'}[key]);all.value='';select.append(all);
    values.forEach(v=>{const o=create('option',v);o.value=v;select.append(o);});
    select.onchange=()=>renderPlaces(true);ui[key]=select;label.append(select);byId('map-filters').append(label);
  }
  function matches(record,includeRegion=true) {
    return Object.keys(ui).every(k=>(k==='region' && !includeRegion)||!ui[k].value||ui[k].value===record[k]);
  }
  function detail(p) {
    const panel=byId('place-detail');panel.replaceChildren();
    if(!p){panel.append(create('h3','No mapped institution matches these filters'),create('p','Try a wider region or use the international list below.'));return;}
    const icon=create('img');icon.src='icons/3d/'+(pictogram[p.media]||'link')+'.svg';icon.alt='';icon.className='place-icon';
    const links=create('div',undefined,'source-links');
    links.append(anchor('Teaching or reuse guidance',p.practice_url),anchor('Institution location',p.location_url),anchor('City coordinates',p.coordinate_url));
    panel.append(icon,create('p',p.city+' · '+p.country,'chapter-label'),create('h3',p.name),create('p',p.media+' · '+p.discipline,'place-fields'),create('p',cases.get(p.media).practice),links);
    const open=create('button','Inspect this media type →','text-action');
    open.type='button';open.onclick=()=>{
      const options=[...byId('axis-0').options];byId('axis-0').value=options.find(o=>o.textContent===p.media).value;
      const discipline=[...byId('axis-1').options].find(o=>o.textContent===p.discipline);if(discipline)byId('axis-1').value=discipline.value;
      byId('axis-0').dispatchEvent(new Event('change'));document.querySelector('[data-tab="rights"]').click();
    };
    panel.append(open);
  }
  function select(p,fromList=false) {
    current=p;detail(p);
    for(const b of byId('place-list').querySelectorAll('button')) b.setAttribute('aria-pressed',String(b.dataset.name===p?.name));
    if(p && fromList && map) map.panTo([p.lat,p.lon],{animate:!reduce.matches});
    if(pins)pins.eachLayer(m=>{const active=m.options.title===p?.name;m.getElement()?.classList.toggle('selected-pin',active);m.setZIndexOffset(active?300:0);});
  }
  function renderPlaces(reframe=false) {
    const visible=places.filter(p=>matches(p));const global=data.geography.unlocated.filter(r=>matches(r,false));const unplaced=byId('intl-list');
    byId('map-count').textContent=visible.length+' mapped '+(visible.length===1?'institution':'institutions')+' · '+global.length+' international '+(global.length===1?'example':'examples');
    byId('place-list').replaceChildren();unplaced.replaceChildren();if(pins)pins.clearLayers();
    for(const p of visible){
      const b=create('button',p.name);b.type='button';b.dataset.name=p.name;b.onclick=()=>select(p,true);byId('place-list').append(b);
      if (!pins)continue;
      const node=create('span',undefined,'pin-core');const img=create('img');img.alt='';img.src='icons/'+mediaRows.get(p.media).icon+'.svg';node.append(img);
      const icon=L.divIcon({className:'atlas-pin',html:node,iconSize:[34,34],iconAnchor:[17,28]});
      L.marker([p.lat,p.lon],{icon,title:p.name,alt:p.name+', '+p.city,keyboard:true}).addTo(pins).bindTooltip(p.name).on('click',()=>select(p));
    }
    if(!global.length)unplaced.append(create('li','No international venue matches the selected media and discipline.'));
    global.forEach(r=>{
      const entry=cases.get(r.media);const li=create('li');li.append(anchor(entry.venue_and_region,entry.source_urls.split(' | ')[0]),create('span',r.media+' · '+r.discipline));unplaced.append(li);
    });
    if(!visible.length&&global.length)byId('international').open=true;
    select(visible.find(p=>p.name===current?.name)||visible[0]||null);
    if(map&&reframe){
      if(visible.length===1)map.setView([visible[0].lat,visible[0].lon],5,{animate:false});
      else if(visible.length>1)map.fitBounds(visible.map(p=>[p.lat,p.lon]),{padding:[30,30],maxZoom:4,animate:false});
      else map.setView(origin.center,origin.zoom,{animate:false});
    }
  }
  function startMap(){
    if(map){requestAnimationFrame(()=>map.invalidateSize());return;}
    if(!window.L){byId('map-status').textContent='Use the place list to explore the same records.';renderPlaces();return;}
    map=L.map('world-map',{minZoom:.5,zoomSnap:.25,maxZoom:17,scrollWheelZoom:false,worldCopyJump:false,zoomAnimation:!reduce.matches}).setView(origin.center,origin.zoom);
    map.createPane('baseLand');map.getPane('baseLand').style.zIndex='150';
    map.attributionControl.setPrefix(false);
    const baseline=L.layerGroup().addTo(map);
    fetch('data/world-land.geojson').then(r=>{if(!r.ok)throw Error();return r.json();}).then(shape=>{
      L.geoJSON(shape,{pane:'baseLand',interactive:false,style:{stroke:true,color:'#93abb3',weight:.7,fillColor:'#e1e8dc',fillOpacity:1}}).addTo(baseline);
    }).catch(()=>{});
    const tiles=L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,noWrap:true,updateWhenIdle:true,attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a> · <a href="https://www.naturalearthdata.com/">Natural Earth</a>'});
    tiles.on('tileload',()=>{tileLoaded=true;byId('map-status').textContent='Pan or zoom to inspect a city. Select a pin or its name to open the evidence.';});
    tiles.on('tileerror',()=>{if(!tileLoaded)byId('map-status').textContent='Street tiles are unavailable. Use the bundled world outline, markers and place list.';});
    tiles.addTo(map);pins=L.layerGroup().addTo(map);
    byId('map-status').textContent='Pan or zoom to inspect a city. The place list offers the same evidence.';
    requestAnimationFrame(()=>{map.invalidateSize();renderPlaces(true);});
  }
  byId('map-reset').onclick=()=>{Object.values(ui).forEach(s=>s.value='');byId('international').open=false;renderPlaces(true);};
  document.querySelector('[data-tab="places"]').addEventListener('click',()=>requestAnimationFrame(startMap));
  renderPlaces();
})();
