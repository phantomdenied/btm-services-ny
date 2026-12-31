import re,zipfile,math
from pathlib import Path
z=zipfile.ZipFile('counties.zip')
s=z.read(z.namelist()[-1]).decode()
ids={'36027':'Dutchess','36079':'Putnam','36119':'Westchester','09001':'Fairfield'}
def xy(x,y):
 return round((x+74.27)*380,1),round((42.15-y)*506,1)
def path(r):
 return 'M'+' '.join('%g,%g'%p for p in r)+'Z'
out=['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 740" width="100%" role="img" aria-labelledby="title desc">
<title id="title">BTM Services NY service area</title><desc id="desc">Dutchess, Putnam and Westchester counties in New York, and Fairfield County in Connecticut. County outlines from the 2021 U.S. Census Bureau cartographic boundary file at 1:500,000.</desc>
<rect width="640" height="704" fill="#b9dff6"/>
<g stroke="#fff" stroke-width="1.7" stroke-linejoin="round" fill-rule="evenodd">''']
areas=[]
for item in s.split('<Placemark')[1:]:
 def field(k):return re.search(r'<th>'+k+r'</th>\s*<td>([^<]+)',item)[1]
 if field('STUSPS') not in ('NY','NJ','CT','MA','PA'):continue
 code=field('GEOID')
 served=code in ids
 rings=[]
 for coords in re.findall('<coordinates>(.*?)</coordinates>',item,re.S):
  pts=[xy(*map(float,p.split(',')[:2])) for p in coords.split()]
  if not pts:continue
  xs,ys=zip(*pts)
  if min(xs)>645 or max(xs)<-5 or min(ys)>675 or max(ys)<-5:continue
  rings.append(pts)
 if not rings:continue
 color='#e8eef1'
 if served:
  assert field('NAME')==ids[code]
  color='#0759ac' if code!='09001' else '#007087'
  print(code,field('NAME'),[(min(v),max(v)) for v in zip(*max(rings,key=len))])
 areas.append((served,'<path fill="'+color+'" d="'+''.join(map(path,rings))+'"/>'))
assert sum(a for a,b in areas)==4
out.extend(b for a,b in sorted(areas))
out.append('''</g><g font-family="Arial,sans-serif" text-anchor="middle">
<g font-size="21" font-weight="bold" fill="#52657a" letter-spacing="2">
<text x="58" y="209">NEW<tspan x="58" dy="26">YORK</tspan></text><text x="516" y="256">CONNECTICUT</text>
</g>
<g fill="white" font-size="23" font-weight="bold">
<text x="212" y="201">Dutchess</text>
<text x="202" y="376">Putnam</text>
<text x="205" y="476" transform="rotate(-36 205 476)" font-size="21">Westchester</text>
<text x="351" y="429">Fairfield</text>
</g>
<g fill="#2f698c" font-style="italic" font-size="19"><text x="425" y="555" transform="rotate(-17 425 555)">Long Island Sound</text></g>
<g fill="#102b49"><text x="590" y="49" font-size="20" font-weight="bold">N</text><path d="M590 56l-12 39 12-7 12 7z"/>
<path d="M25 590v9h73.4v-9" stroke="#102b49" stroke-width="4" fill="none"/><text x="62" y="579" font-size="18">10 mi</text></g>
<rect y="671" width="640" height="69" fill="#071e39"/>
<text x="320" y="700" font-size="22" font-weight="bold" fill="white">BTM Services NY  |  Service area</text>
<text x="320" y="725" font-size="16" fill="#bdd8f2">County boundaries from the U.S. Census Bureau, 2021</text>
</g></svg>''')
for design in ('01', '03'):
    Path(f'docs/designs/{design}/service-area.svg').write_text('\n'.join(out))
