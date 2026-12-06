import React from 'react';
import {AbsoluteFill,Composition,interpolate,registerRoot,useCurrentFrame,useVideoConfig} from 'remotion';
import g from './geometry.json';
const dim='#b8c4db',ivory='#fff3d2',aqua='#5bebdf',violet='#ba90ff',gold='#ffd489',pink='#ff8599';
const shots=[
 {k:'OER / THE TIMING GAP',a:'A lesson travels.',b:'Its rights travel with it.',c:'Generative AI can draft a new lesson before a partner can review it.'},
 {k:'01 / HISTORICAL CHANGE',a:'From courseware',b:'to cooperation.',c:'Four historical periods trace how materials and permissions moved across borders.'},
 {k:'02 / MULTIMEDIA PRODUCTION',a:'One lesson.',b:'Many permissions.',c:'A text, its example code and its data can carry different terms.'},
 {k:'02 / THE TAXONOMY',a:'Choose the component.',b:'Then the context.',c:'12 media types, 4 disciplinary settings and 4 legal settings.'},
 {k:'03 / FUTURE RESEARCH',a:'What survives',b:'the handoff?',c:'18 works inform six priorities for testing learning, reuse and stewardship.'}
];
const clamp=x=>Math.max(0,Math.min(1,x));
function project(v,ang,tilt,sc,cx,cy){let [x,y,z]=v;let a=x*Math.cos(ang)+z*Math.sin(ang),b=-x*Math.sin(ang)+z*Math.cos(ang);let yy=y*Math.cos(tilt)-b*Math.sin(tilt),zz=y*Math.sin(tilt)+b*Math.cos(tilt);let k=5.7/(5.7-zz*.27);return [cx+a*sc*k,cy-yy*sc*k];}
const path=(pts,close=false)=>pts.map((q,i)=>(i?'L':'M')+q.map(x=>x.toFixed(1)).join(',')).join(' ')+(close?'Z':'');
const stars=Array.from({length:75},(_,i)=>[Math.sin(i*731+3)*.5+.5,Math.sin(i*913+41)*.5+.5,i%8===0?1.9:.9]);
function Ground({time}){
 const v=391;return <g>{g.grid.map((ab,i)=>{const pts=ab.map(([x,y])=>{const depth=y+4;let k=1/(.8+depth*.15);return [650+x*105*k,v+245*k];});return <path key={i} d={path(pts)} stroke={i%3===0?'#8d588e':'#6c4778'} opacity={.36} strokeWidth="1.4"/>;})}
 {Array.from({length:10},(_,i)=>{let z=(i+time*.50)%10;let d=392+Math.pow(z/10,2.6)*352;return <path key={i} d={'M0 '+d+' H1280'} stroke="#ef8aaa" strokeWidth=".9" opacity={.17+z*.014}/>;})}</g>;
}
function Sun({frame,large=false}){const y=330-12*Math.sin(frame/110),rad=large?147:106;
 return <g><defs><clipPath id="disc"><path d={path(g.ring.map(([x,v])=>[947+rad*x,y+rad*v]),true)}/></clipPath></defs><g clipPath="url(#disc)"><rect x={947-rad-2} y={y-rad-2} width={2*rad+4} height={2*rad+4} fill="url(#sun)"/>{Array.from({length:13},(_,i)=><rect key={i} x="720" y={y+i*12+10} width="458" height={1+i*.43} fill="#382537"/>)}</g></g>;}
function Folio({time,mode,local}){
 const cx=938,cy=385,ang=-.5+.14*Math.sin(time*.38),tilt=.63;const colors=[aqua,gold,violet];let sep=(mode===2?.62:.31);
 return <g>{[0,1,2].map((k)=>{let y=(k-1)*sep;const pos=(x,depth,h=0)=>project([x,y+h,depth],ang,tilt,75,cx,cy);
 const left=-1.7,right=1.7,lo=-1.05,hi=1.05;
 const top=[[left,lo],[right,lo],[right,hi],[left,hi]].map(([x,z])=>pos(x,z));
 const side=[pos(left,hi),pos(right,hi),pos(right,hi,-.18),pos(left,hi,-.18)];
 const edge=[pos(right,hi),pos(right,lo),pos(right,lo,-.18),pos(right,hi,-.18)];
 return <g key={k}><path d={path(side,true)} fill="#182a39" stroke={colors[k]} strokeWidth="1.7"/><path d={path(edge,true)} fill="#394054" stroke={colors[k]} strokeWidth="1.3"/><path d={path(top,true)} fill={['#153c49','#3e3634','#35284c'][k]} stroke={colors[k]} strokeWidth="2.4"/>{[0,1,2,3].map((j)=><path key={j} d={path([pos(-1.16,-.58+j*.28,.012),pos(j===3?.27:1.13,-.58+j*.28,.012)])} stroke={colors[k]} strokeWidth="2.6" opacity=".8"/>)}</g>;})}</g>;
}
function Orb({time}){
 const curves=[...g.meridians,...g.latitudes];return <g>{curves.map((c,i)=><path key={i} d={path(c.map(x=>project(x,time*.26,-.25,130,947,351)))} fill="none" stroke={i<8?aqua:gold} opacity={i<8?.65:.88} strokeWidth={i<8?1.6:2}/>)}
 {[[0,1,0],[.8,.5,.32],[-.49,-.5,.7]].map((v,i)=>{let [x,y]=project(v,time*.26,-.25,130,947,351);return <circle key={i} cx={x} cy={y} r="7" fill={[aqua,gold,pink][i]}/>;})}</g>
}
function Sector({n,frame,local,time}){if(n===3)return <Orb time={time}/>;if(n===1)return <g>{[0,1,2,3].map((i)=>{const x=781+i*105,y=422-i*30;return <g key={i} opacity={clamp(local*1.7-i*.12)}><line x1={x} y1={y-75} x2={x} y2="500" stroke={[aqua,gold,violet,pink][i]} strokeWidth="2"/><circle cx={x} cy={y-75} r="7" fill={ivory}/><text x={x} y={y+30} fill={ivory} fontFamily="Liberation Sans" fontSize="17" textAnchor="middle">{['1999','2007','2014','2020'][i]}</text></g>;})}</g>;if(n===4)return <g><Orb time={time}/><rect x="807" y="329" width="279" height="54" rx="4" fill="#182039" stroke={aqua}/><text x="946" y="364" fontSize="23" textAnchor="middle" fill={ivory} fontFamily="Liberation Sans">6 direct · 12 adjacent</text></g>;return <Folio time={time} mode={n} local={local}/>;}
function Stage(){
 const f=useCurrentFrame(),{fps}=useVideoConfig(),time=f/fps,n=Math.min(4,Math.floor(time/6)),local=(time%6)/6,s=shots[n];
 const opacity=clamp(local*8)*clamp((1-local)*12),rise=interpolate(clamp(local*3),[0,1],[15,0]);
 return <AbsoluteFill style={{background:'#120e25'}}><svg width="1280" height="720" viewBox="0 0 1280 720" role="img">
 <defs><linearGradient id="sky" x1="0" y1="0" x2=".9" y2="1" gradientUnits="objectBoundingBox"><stop stopColor="#0a0e22"/><stop offset=".58" stopColor="#1e1733"/><stop offset="1" stopColor="#53344a"/></linearGradient><radialGradient id="bloom"><stop stopColor="#dc8299" stopOpacity=".5"/><stop offset="1" stopColor="#87538f" stopOpacity="0"/></radialGradient><linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop stopColor="#fff1be"/><stop offset=".48" stopColor="#ffd092"/><stop offset="1" stopColor="#f37c9c"/></linearGradient><linearGradient id="shade"><stop stopColor="#0a1021" stopOpacity=".92"/><stop offset=".7" stopColor="#10102a" stopOpacity=".82"/><stop offset="1" stopColor="#10102a" stopOpacity="0"/></linearGradient></defs>
 <rect width="1280" height="720" fill="url(#sky)"/><ellipse cx="948" cy="331" rx="333" ry="272" fill="url(#bloom)"/>{stars.map(([x,y,r],i)=><circle key={i} cx={x*1274} cy={y*320} r={r} fill="#f6dcbe" opacity={.38+.24*Math.sin(time*.6+i)}/>)}
 <Sun frame={f} large={n===0||n===1}/><path d="M0 420L110 399 170 407 236 382 272 405 326 388 374 408 435 390 520 415 660 389 748 411 803 378 840 398 882 371 914 394 973 383 1004 398 1070 372 1122 389 1175 362 1210 381 1280 363V526H0Z" fill="#221d34"/><Ground time={time}/><rect width="790" height="720" fill="url(#shade)"/>
 <g opacity={opacity}><Sector n={n} frame={f} local={local} time={time}/></g>
 <text x="57" y="56" fill="#f5dfbc" fontSize="17" letterSpacing="4" fontFamily="Liberation Sans">IGHE  /  OER RESEARCH FILM</text><text x="1223" y="56" textAnchor="end" fill={dim} fontSize="15" letterSpacing="2" fontFamily="Liberation Sans">LUYAO ZHANG  /  2026</text>
 <g opacity={opacity} transform={'translate(0 '+rise+')'}><text x="57" y="233" letterSpacing="3" fill={aqua} fontFamily="Liberation Sans" fontWeight="bold" fontSize="18">{s.k}</text><text x="53" y="321" fill={ivory} fontFamily="Liberation Serif" fontSize={n===3?61:71} fontWeight="bold">{s.a}</text><text x="53" y="397" fill={n===2?aqua:gold} fontFamily="Liberation Serif" fontSize={n===0?52:62} fontStyle="italic">{s.b}</text>
 <path d="M57 436H159" stroke={pink} strokeWidth="3"/><foreignObject x="57" y="466" width="574" height="100"><div xmlns="http://www.w3.org/1999/xhtml" style={{color:'#efecf3',font:'24px/1.35 Liberation Sans, sans-serif'}}>{s.c}</div></foreignObject></g>
 <line x1="57" y1="641" x2="1221" y2="641" stroke="#66576f"/><rect x="57" y="639.5" width={1164*f/719} height="3" fill={aqua}/><text x="57" y="682" fill={dim} fontSize="16" fontFamily="Liberation Sans">{n===4?'github.com/sunshineluyao/OER-SDGs-SoK':'The Open Educational Resources Ecosystem for the Sustainable Development Goals'}</text><text x="1220" y="682" fill={gold} fontSize="18" fontFamily="Liberation Sans" textAnchor="end">{String(n+1).padStart(2,'0')} / 05</text>
 </svg></AbsoluteFill>
}
registerRoot(()=> <Composition id="OERAtlas" component={Stage} durationInFrames={720} fps={24} width={1280} height={720}/>);
