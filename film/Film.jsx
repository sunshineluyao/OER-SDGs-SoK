import React from 'react';
import {AbsoluteFill, Composition, registerRoot, spring, useCurrentFrame} from 'remotion';
import geom from './geometry.json';
import shots from './storyboard.json';

const C={bg:'#102538',deep:'#071928',paper:'#F6F9FA',ink:'#122A40',line:'#526C80',mute:'#B5CAD5',blue:'#7CC8F4',teal:'#69D9C9',violet:'#D1ABE4',coral:'#FF8B7E',gold:'#FBD69B'};
const font='Liberation Sans, Arial, sans-serif';
const clamp=(t,a=0,b=1)=>Math.max(a,Math.min(b,t));
const ease=t=>1-Math.pow(1-clamp(t),3);
const lerp=(a,b,t)=>a+(b-a)*t;
const pop=(f,d=0)=>spring({frame:Math.max(0,f-d),fps:24,config:{damping:18,stiffness:125,mass:.85}});
const text=(x,y,s,size=20,color=C.paper,weight=500,extra={})=><text x={x} y={y} fill={color} fontSize={size} fontWeight={weight} fontFamily={font} {...extra}>{s}</text>;
function Orb({x,y,r,frame,opacity=.5}){
 const a=frame*.0035-.45,tilt=-.23,cos=Math.cos,sin=Math.sin;
 const project=([i,j,k])=>{const xx=i*cos(a)+k*sin(a),z=-i*sin(a)+k*cos(a);return [xx*r,(j*cos(tilt)-z*sin(tilt))*r]};
 return <g transform={`translate(${x} ${y})`} opacity={opacity}><circle r={r} fill="url(#globe)" stroke={C.blue} strokeWidth="1.1"/>{[...geom.meridians,...geom.latitudes].map((line,i)=><polyline key={i} points={line.map(p=>project(p).map(v=>v.toFixed(1)).join(',')).join(' ')} fill="none" stroke={i%4===0?C.teal:C.blue} strokeWidth="1" opacity=".53"/>)}</g>
}
function Tile({x,y,w=170,h=58,depth=18,top='#D5E8EE',left='#6498A5',right='#427885',children,opacity=1}){
 const half=w/2;const ring=`0,${-h/2} ${half},0 0,${h/2} ${-half},0`;
 return <g transform={`translate(${x} ${y})`} opacity={opacity}><polygon points={`${-half},0 0,${h/2} 0,${h/2+depth} ${-half},${depth}`} fill={left}/><polygon points={`0,${h/2} ${half},0 ${half},${depth} 0,${h/2+depth}`} fill={right}/><polygon points={ring} fill={top} stroke="#14374B" strokeWidth="1"/>{children}</g>
}
function Symbol({kind}) {
 const p={fill:'none',stroke:C.ink,strokeWidth:4,strokeLinecap:'round',strokeLinejoin:'round'};
 if(kind==='code')return <g {...p}><path d="M-12 -9L-22 0l10 9M12 -9l10 9-10 9M5 -13l-9 26"/></g>;
 if(kind==='data')return <g {...p}><ellipse cy="-9" rx="18" ry="6"/><path d="M-18 -9V9c0 8 36 8 36 0V-9M-18 0c0 8 36 8 36 0"/></g>;
 if(kind==='chart')return <g {...p}><path d="M-20 -15v31h42M-13 8l9-9 9 3 14-15"/></g>;
 if(kind==='check')return <path {...p} d="M-16 0l11 10 22-24"/>;
 return <g {...p}><path d="M0 -8c-8-5-15-6-23-5v25c9-1 17 1 23 5 6-4 14-6 23-5v-25c-8-1-15 0-23 5zM0 -8v25"/></g>;
}
function Label({x,y,tone=C.teal,children}){
 return <g transform={`translate(${x} ${y})`}><circle r="4" fill={tone}/>{text(13,6,children,18,C.paper,600)}</g>
}
function Route({frame,d='M680 376 Q900 140 1165 300',tone=C.coral}){
 const n=ease(frame/35);
 return <g><path d={d} fill="none" stroke={tone} strokeWidth="2.4" strokeDasharray="5 8" opacity=".6"/><path d={d} fill="none" stroke={tone} strokeWidth="4" pathLength="100" strokeDasharray="100" strokeDashoffset={(1-n)*100} opacity=".9"/></g>;
}
function Opening({f,F}){
 const p=pop(f,6),q=pop(f,22);
 return <g><Orb x={993} y={332} r={199} frame={F} opacity={.69}/><Route frame={f-6}/>
 <g transform={`translate(${lerp(655,822,p)} ${lerp(422,383,p)}) rotate(${lerp(-15,-7,p)})`}>
 <rect x="-84" y="-91" width="166" height="188" rx="8" fill="#497684"/><rect x="-92" y="-101" width="166" height="188" rx="8" fill="#F1F1E6"/><rect x="-68" y="-73" width="49" height="7" fill="#00758F"/>{text(-69,-23,'Aa',43,C.ink,700)}{[-4,11,26,41].map((y,i)=><rect key={y} x="-67" y={y} width={i%2?78:103} height="4" fill="#92A6AB"/>)}</g>
 <g opacity={q} transform={`translate(1038 ${lerp(389,358,q)}) rotate(8)`}><rect x="-50" y="-36" width="100" height="74" rx="13" fill={C.coral}/>{text(0,15,'?',48,C.ink,700,{textAnchor:'middle'})}</g>
 <Label x={743} y={513}>Translation ready</Label><Label x={978} y={513} tone={C.coral}>Permission to share?</Label></g>
}
const periods=['1999–2006','2007–2013','2014–2019','2020–2025'];
function History({f,F}){
 return <g><Orb x={1027} y={320} r={170} frame={F} opacity={.26}/><path d="M684 455Q859 403 1166 227" fill="none" stroke={C.teal} strokeDasharray="4 8" strokeWidth="2"/>
 {periods.map((period,i)=>{const z=pop(f,5+i*9),x=721+i*128,y=454-i*55;return <g key={period} opacity={clamp(z)} transform={`translate(0 ${(1-z)*37})`}><Tile x={x} y={y} w={123} h={50} depth={17+i*3} top={[C.blue,C.teal,C.violet,C.gold][i]}><g transform="translate(0 -1) scale(.65 .57)"><Symbol kind={['book','code','data','chart'][i]}/></g></Tile>{text(x,y+67,period,17,C.paper,650,{textAnchor:'middle'})}</g>})}</g>
}
function Permissions({f}){
 const columns=[{x:749,y:351,c:C.blue,k:'book',name:'Text',what:'Credit & changes'},{x:934,y:311,c:C.teal,k:'code',name:'Code',what:'License & notice'},{x:1117,y:351,c:C.violet,k:'data',name:'Data',what:'Access & consent'}];
 return <g><path d="M738 494Q936 562 1130 494" fill="none" stroke="#628295" strokeWidth="2" strokeDasharray="5 7"/>{columns.map((col,i)=>{const z=pop(f,5+i*6),p=ease((f-16)/28);const x=lerp(930,col.x,p),y=lerp(395-i*22,col.y,p);return <g key={col.k} opacity={z}><Tile x={x} y={y+14} w={150} h={64} depth={17} top="#31586B" left="#1C3A4E" right="#183246"/><Tile x={x} y={y-6} w={158} h={69} depth={15} top={col.c}><g transform="scale(.9 .75)"><Symbol kind={col.k}/></g></Tile><g opacity={p}>{text(col.x,453,col.name,25,C.paper,700,{textAnchor:'middle'})}{text(col.x,479,col.what,16,C.mute,500,{textAnchor:'middle'})}</g></g>})}</g>
}
function Evidence({f}){
 const p=pop(f,4),q=ease((f-15)/29);return <g>
 <g transform={`translate(702 ${lerp(274,242,p)})`} opacity={p}><rect width="195" height="213" rx="13" fill="#21465A" stroke="#53798A"/><rect x="20" y="26" width="104" height="8" rx="4" fill={C.teal}/>{[60,80,100].map(y=><line key={y} x1="21" x2="151" y1={y} y2={y} stroke="#8DAAB3" strokeWidth="3"/>)}<circle cx="149" cy="159" r="22" fill={C.teal}/><g transform="translate(149 159) scale(.6)"><Symbol kind="check"/></g></g>
 <g opacity={q}><path d="M907 355h34" stroke={C.coral} strokeWidth="3" strokeDasharray="4 4"/><rect x="950" y="215" width="234" height="238" rx="13" fill="#F0F2E9"/>{text(972,247,'Fresh data',19,C.ink,700)}<path d="M980 275v135h165" fill="none" stroke="#466779" strokeWidth="3"/>{[[1001,391],[1023,373],[1042,380],[1069,343],[1094,352],[1126,302]].map(([x,y],i)=><circle key={i} cx={x} cy={y} r={6*clamp((f-24-i*3)/8)} fill="#007F83"/>)}<path d="M1000 390l126-88" stroke="#00648D" strokeWidth="2.5" strokeDasharray="5 4" opacity={clamp((f-43)/12)}/></g>
 <Label x={712} y={499}>A documented adaptation</Label><Label x={958} y={499} tone={C.coral}>A proposed test</Label></g>
}
function End({f,F}){
 const p=pop(f,4);const xs=[['book',C.blue,-1.8],['code',C.teal,.28],['chart',C.gold,2.4]];
 return <g><Orb x={934} y={348} r={155} frame={F} opacity={.76}/><ellipse cx="934" cy="354" rx="225" ry="88" fill="none" stroke={C.coral} strokeWidth="2" transform="rotate(-13 934 354)"/>
 {xs.map(([k,c,a],i)=>{let phase=a+f*.004;let x=935+207*Math.cos(phase),y=345+96*Math.sin(phase)-42*Math.cos(phase);return <g key={k} opacity={p}><Tile x={x} y={y} w={91} h={42} depth={12} top={c}><g transform="scale(.63 .57)"><Symbol kind={k}/></g></Tile></g>})}
 {text(934,546,'OER Atlas  /  Public research explorer',19,C.paper,600,{textAnchor:'middle'})}</g>
}
const views=[Opening,History,Permissions,Evidence,End];
function Scene({idx,f,F,opacity,offset}){
 const s=shots[idx],View=views[idx],phase=ease((f+2)/15);
 return <g opacity={opacity} transform={`translate(${offset} 0)`}>
 <g transform={`translate(${(1-phase)*-23} 0)`} opacity={phase}>
 {text(72,204,s.kicker,21,C.teal,650)}
 {s.title.map((v,i)=>text(68,294+i*82,v,idx===4?70:75,C.paper,700,{key:v,letterSpacing:-3}))}
 {text(72,443,s.accent,30,idx===0||idx===3?C.coral:C.gold,550)}
 </g><View f={f} F={F}/></g>
}
function Film(){
 const F=useCurrentFrame(),t=F/24;let idx=shots.findIndex(s=>t<s.end);if(idx<0)idx=4;
 const start=Math.round(shots[idx].start*24),f=F-start,k=idx===0?1:ease(f/8);
 return <AbsoluteFill style={{background:C.bg}}><svg viewBox="0 0 1280 720" width="100%" height="100%">
 <defs><linearGradient id="back" x2="1" y2="1" gradientUnits="objectBoundingBox"><stop stopColor="#0B2032"/><stop offset="1" stopColor="#17374C"/></linearGradient><radialGradient id="globe"><stop stopColor="#2C5A6F" stopOpacity=".7"/><stop offset="1" stopColor="#0D273B"/></radialGradient><pattern id="grid" width="25" height="25" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#8BB1BB" opacity=".19"/></pattern></defs>
 <rect width="1280" height="720" fill="url(#back)"/><rect x="643" y="103" width="579" height="459" rx="26" fill="url(#grid)"/>
 <g transform="translate(76 61)"><path d="M0 6l15-8 15 8-15 8z" fill={C.teal}/><path d="M0 12l15 8 15-8" fill="none" stroke={C.coral} strokeWidth="3"/></g>
 {text(124,77,'OER ATLAS',20,C.paper,700,{letterSpacing:2})}{text(269,77,'Research film',18,C.mute,500)}
 {shots.map((s,i)=><g key={i}><circle cx={1070+i*32} cy="70" r={i===idx?6:4} fill={i===idx?C.coral:i<idx?C.teal:'#577284'}/></g>)}
 {idx>0&&k<1&&<Scene idx={idx-1} f={140} F={F} opacity={1-k} offset={-36*k}/>}<Scene idx={idx} f={f} F={F} opacity={k} offset={26*(1-k)}/>
 <line x1="72" x2="1206" y1="578" y2="578" stroke="#486576"/>{text(72,631,shots[idx].evidence,shots[idx].evidence.length>94?19:22,C.paper,500)}
 {shots.map((s,i)=>{const x=72+s.start/30*1133,w=(s.end-s.start)/30*1133-7;return <g key={s.start}><rect x={x} y="675" width={w} height="4" fill="#3A586C"/><rect x={x} y="675" width={Math.max(0,w*clamp((t-s.start)/(s.end-s.start)))} height="4" fill={i===idx?C.coral:C.teal}/></g>})}
 </svg></AbsoluteFill>
}
registerRoot(()=> <Composition id="OERAtlas" component={Film} durationInFrames={720} fps={24} width={1280} height={720}/>);
