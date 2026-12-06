"""Draw four vector illustrations for the IGHE interdisciplinary briefings."""
from pathlib import Path
from xml.sax.saxutils import escape
here=Path(__file__).resolve().parent
def save(name,label,art):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128"><title>{escape(label)}</title><circle cx="64" cy="64" r="59" fill="#F7FBFD" stroke="#C4DAE5" stroke-width="3"/><ellipse cx="65" cy="104" rx="39" ry="5" fill="#D5E4ED"/><g stroke="#15384B" stroke-width="3.3" stroke-linecap="round" stroke-linejoin="round">{art}</g></svg>'
    (here/f'{name}.svg').write_text(svg)
save('renewal','Creative destruction: a new method displaces an established one','''
<path d="m17 74 30-7 20 8-28 10z" fill="#c6d4df"/><path d="m17 74 22 11v14L17 88z" fill="#7897a9"/><path d="m39 85 28-10v14L39 99z" fill="#a6bbca"/>
<path d="m58 60 31-13 23 10-31 14z" fill="#b1ebe2"/><path d="m58 60 23 11v28L58 86z" fill="#168c8b"/><path d="m81 71 31-14v28L81 99z" fill="#46b9aa"/>
<path d="M24 59c4-18 15-25 31-27l11-1" fill="none" stroke="#cb6048" stroke-width="7"/><path d="m59 21 12 10-11 10" fill="none" stroke="#cb6048" stroke-width="7"/>
<path d="m82 34 6-9 6 8-4 10z" fill="#f5c852"/>''')
save('open-web','Open Web software: connected pages that others can build on','''
<path d="m55 31 42-4 5 36-43 4z" fill="#54b6aa"/><path d="m49 27 44-4 4 35-44 5z" fill="#fafffd"/><path d="m51 37 42-4" fill="none" stroke="#2f7893"/><circle cx="57" cy="32" r="1.4" fill="#e87356" stroke="none"/>
<path d="m25 53 46-3 4 36-46 4z" fill="#388caf"/><path d="m20 48 46-3 4 36-46 4z" fill="#e4f7fc"/><path d="m21 59 45-3m-36 12 15-1m-15 8 22-2" fill="none" stroke="#2f7893"/><path d="m77 75 8-8m-2 24 12-10" fill="none" stroke="#bf5d46" stroke-width="5"/><g fill="#f5c852"><circle cx="76" cy="78" r="7"/><circle cx="100" cy="76" r="7"/><circle cx="80" cy="95" r="7"/></g>''')
save('reflection','Confucius: a reader pauses to reflect on an open book','''
<path d="M18 75q19-6 43 4 19-13 45-10l1 19q-26-3-44 11-18-10-43-8z" fill="#168c8b"/><path d="M18 68q20-6 43 5 19-13 43-11l1 19q-22-2-43 12-20-10-43-7z" fill="#fff4d8"/><path d="m61 74 1 17m-34-14q13-2 23 2m21 1q11-7 21-8" fill="none" stroke="#468495"/>
<path d="M37 47q-8-17 10-23 6-13 20-7 18-4 21 10 14 13-1 21-19 10-39 2l-13 8z" fill="#c7ece8"/><path d="M54 37q3-13 18-8m-1-6 4 6-6 3" fill="none" stroke="#b95140" stroke-width="4"/>''')
save('experience','John Dewey: a learner tries a new example and records what happened','''
<path d="m20 78 36-9 42 11-38 13z" fill="#f8e6a8"/><path d="m20 78 40 15v8L20 86z" fill="#c7a96a"/><path d="m60 93 38-13v8l-38 13z" fill="#ddbd73"/>
<path d="m43 28 28-3m-24 3 2 21-17 25q-4 8 9 9l38-3q8-1 5-8L62 47l-2-20" fill="#e8f9fb"/><path d="m41 62 11-4 13 3 8-3 10 15q3 6-6 7l-37 2q-10 0-6-6z" fill="#45b4ad"/><path d="m49 45 11-1m-9 9 7-1" fill="none" stroke="#398797"/><path d="m82 54 10 2-4 16-10 5 1-10z" fill="#e78a6c"/><path d="m82 54 4-12 10 3-4 11z" fill="#397d9e"/><path d="m79 68 6 4-7 5z" fill="#203e50"/>''')
for name,w,h,color in [('faculty-opener',748,74,'#dff3fa'),('student-opener',748,90,'#123d67'),('closing-panel',748,104,'#e3f3dc')]:
    (here/f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect x="0" y="0" width="{w}" height="{h}" rx="8" fill="{color}"/></svg>')
