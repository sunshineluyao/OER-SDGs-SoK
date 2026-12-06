import {Circle, Line, Polygon} from '@wanimjs/wanim/core';
import {writeFileSync} from 'node:fs';
const points=(shape,n)=>Array.from({length:n+1},(_,i)=>shape.point_from_proportion(i/n).tolist().map(x=>Number(x.toFixed(5))));
const round=(x)=>Number(x.toFixed(5));
const ring=points(new Circle({radius:1}),96);
const quad=[[-1.55,-.95,0],[1.55,-.95,0],[1.55,.95,0],[-1.55,.95,0]];
const outline=points(new Polygon(...quad),64);
const grid=[];
for(let i=-12;i<=12;i++)grid.push(points(new Line([i,-3,0],[i,18,0]),1));
for(let j=-3;j<=18;j++)grid.push(points(new Line([-12,j,0],[12,j,0]),1));
const meridians=[],latitudes=[];
for(let j=0;j<8;j++){const a=j*Math.PI/8;meridians.push(ring.map(([x,y])=>[round(x*Math.cos(a)),y,round(x*Math.sin(a))]));}
for(const h of [-.75,-.42,0,.42,.75]){const f=Math.sqrt(1-h*h);latitudes.push(ring.map(([x,y])=>[round(f*x),h,round(f*y)]));}
writeFileSync(new URL('geometry.json',import.meta.url),JSON.stringify({generator:'Wanim 0.1.3',ring,outline,grid,meridians,latitudes})+'\n');
