from runtime import *
import re,zipfile,numpy as np
z=zipfile.ZipFile(archive)
names=z.namelist()
assert not z.testzip()
assert len(set(names))==len(names) and len(names)<200
assert names[0]=='manifest.json' and all(('..' not in path and not path.startswith('/')) for path in names)
for fn in names:
 assert z.read(fn)==Path('src',fn).read_bytes()
data=z.read('manifest.json').decode()
assert len(data.encode())<256*1024
m=json.loads(data)
assert m==manifest
ref=set(re.findall(r'"((?:images|fonts|shaders)/[^"]+)"',data))
assert ref<=set(names)
assert re.fullmatch('[a-z0-9_-]{1,40}',m['id'])
assert len(m['player']['variants'])<=8
assert not set(re.findall(r'\$(\w+)',data))-settings.keys()
assert len(settings)==len(m['settings'])
keys=[row['key'] if type(row)==dict else row for b in m['pages'][-1]['blocks'] if b['type']=='settings' for row in b['keys']]
assert set(keys)==set(settings),set(keys)^set(settings)
assert len(keys)==len(set(keys))
for opt in m['settings']:
 if opt['type']=='select':assert opt['default'] in [k['value'] for k in opt['options']],opt
 if opt['type']=='slider':assert opt['min']<=opt['default']<=opt['max']
print('ZIP CRC, references, settings OK',len(names),len(ref),len(data.encode()),len(keys))

def check_navigation(program):
 bar=m['bar']
 pages={p['id']:p for p in m['pages']}
 routes=[t.get('page',t.get('tab')) for t in bar['tabs']]
 assert routes==['home','explore','mochy','library','search']
 assert all(pages[r]['background']['color']=='#000000' for r in routes)
 editor=m['player']['editor']
 assert editor=='liquid_glass_settings' and pages[editor]['title']=='Liquid glass'
 assert pages[editor]['inSettings'] and any(b.get('page')==editor for b in pages['mochy']['blocks'])
 assert bar['shader']=='shaders/scroll.agsl' and bar['uniforms']['glints'].split('|')[0]=='$glints'
 assert bar['collapse']['standalone']=='search' and bar['collapse']['mergeMini']

 # Mochy supplies the pill rectangle in bar pixels, including row padding.
 pad=2*bar['ends']
 width=2*(bar['designWidth']-2*bar['side'])
 height=2*bar['height']
 orb=2*bar['collapse']['height']
 slot=(width-2*pad)/len(routes)
 def rim(f=0,idx=0,lift=0,**changes):
  w,h=round(width+(orb-width)*f),round(height+(orb-height)*f)
  x=pad+idx*slot
  rect=[x+4,16,x+slot-4,h-16] if f==0 else [0]*4
  opts=dict(size=[w,h],density=2,barFold=f,pagePull=0,pageSpeed=0,pageScroll=f,
            pill=rect,pillLift=lift,pillShown=int(f==0),glints=settings['glints'])
  opts.update(changes)
  buf=draw(surface(w,h),effect(program,**opts)).toarray(alphaType=sk.AlphaType.kPremul_AlphaType)
  assert np.all(buf[:,:,:3]<=buf[:,:,3:4]) and not buf[h//2,w//2,3]
  return buf[:,:,3]

 for f in [0,0.25,0.5,0.75,1]:
  assert (rim(f).max()>24)==(0<f<1)
 assert not rim(pageScroll=1,pagePull=1).any()  # scrolled but stationary
 assert not rim(lift=1,pillShown=0).any()
 assert not rim(lift=1,pageSpeed=1,glints=0).any()
 assert not rim(f=1,pageSpeed=1).any()
 peaks=[rim(pageSpeed=0.4,pageScroll=s,pagePull=min(1,3.75*s))[1].argmax() for s in (0,.2,.5,1)]
 assert np.all(np.diff(peaks)>0),peaks

 # No snapping at the four boundaries, even on a moving page or after reversal.
 def trace(idx):
  return rim(idx=idx,lift=1,pageSpeed=0.4,pagePull=1)[1]
 frames=[trace(i/10) for i in range(41)]
 for i in range(40,-1,-1):
  row=frames[i]
  expected=pad+(i/10+0.5)*slot
  peak=np.flatnonzero(row>=0.97*row.max()).mean()+0.5
  assert row.max()>24 and abs(peak-expected)<2,(i,peak,expected)
  assert np.array_equal(row,trace(i/10))
 for left in range(4):
  # At the midpoint Mochy rounds up. Follow the settling pill to that tab.
  levels=[rim(idx=left+0.5+t/2,lift=1-t).max() for t in (0,.25,.5,.75,1)]
  assert all(a>b for a,b in zip(levels,levels[1:])) and levels[-1]==0,levels
 print('Navigation OK: 5 tabs, 41 positions both ways, 4 releases, scroll and fold')

for fn in names:
 if fn.endswith('.png'):
  assert sk.Image.MakeFromEncoded(z.read(fn))
 if fn.endswith('.agsl'):
  source=z.read(fn).decode()
  assert len(source.encode())<=65536 and len(re.findall(r'\.\s*eval\s*\(',source))<=32 and not re.search(r'\b(while|for|do)\s*[\(\{]|^\s*#',source,re.M)
  compiled=sk.RuntimeEffect.MakeForShader(source)
  assert compiled
  print('Skia compiled',fn)
  if "shoulder.agsl" in fn:
   res=draw(surface(640,1210),effect(compiled,size=[640,1210],density=2,cover=rgba(0xff0070c5))).toarray()
   assert res[0:6,80:540,3].max()>65 and res[600,300,3]==0
   continue
  if "cover.agsl" in fn:
   pic=sk.GradientShader.MakeLinear([sk.Point(0,0),sk.Point(75,85)],[0xff12153a,0xffffbd41,0xff6c3bec],None,sk.TileMode.kMirror)
   for bevel in [0,1]:
    pix=draw(surface(660,660),effect(compiled,pic,size=[660,660],density=2,bevel=bevel)).toarray()
    origpic=draw(surface(660,660),pic).toarray()
    assert np.allclose(origpic[150:450,150:450],pix[150:450,150:450],atol=1)
    assert np.abs(pix[0:60].astype(float)-origpic[0:60]).max()>34
    assert np.all(pix[:,:,3]==255)
   continue
  if "scroll.agsl" in fn:
   check_navigation(compiled)
   continue
  if 'liquid_glass' not in fn:
   for t in [0,55,1500]:
    colors=[rgba(0xff2255cc),rgba(0xff000000),rgba(0xffffaa55),rgba(0xff888888)]
    opt=dict(fold=0.0,size=[240,428],time=t,playing=1,level=.22,bass=.45,mid=.34,treble=.44,density=2,played=colors[0],accent=colors[1],remaining=colors[2],cover=colors[3],progress=.25)
    res=draw(surface(240,428),effect(compiled,**opt)).toarray()
    assert np.all(res[:,:,3]==255)
for group in [m['player']['controls'],m['player']['landscape']]:
 row=next(x for x in group['blocks'] if x['type']=='stack' and 'playPause' in json.dumps(x))
 assert row['type']=='stack'
 back,row=row['blocks']
 assert back['when']=='glassButtons' and len([1 for c in back['blocks'] if 'glass' in c])==3
 assert all('action' not in c for c in back['blocks'])
 assert [c.get('width',c.get('size')) for c in back['blocks']]==[c.get('size') for c in row['blocks'] if c.get('when')!='!glassButtons']
 for show in [0,1]:
  acts=[el['action'] for el in row['blocks'] if el.get('when')==('glassButtons' if show else '!glassButtons')]
  assert acts==['previous','playPause','next']
  if show:
   for el in row['blocks']:
    if el.get('when')=='glassButtons':assert el['type']=='button' and 'on' in el
print('Play controls OK, portrait and landscape, glass on and off')
assert set(x.name for x in shader.uniforms())==set('size margin radius density quality kind chrome accent pill pillShown pillLift tabRow press pull morph'.split())|set(m['glass']['uniforms'])
count=0
for d in [1,2,2.75,3.5]:
 for q in [0,1]:
  for k,w,h,r in [(0,350,61,30.5),(0,56,56,28),(0,390,56,0),(1,350,48,24),(2,620,64,32),(3,84,84,42),(3,36,36,18),(3.5,113,92,29),(4,258,150,32),(5,350,61,30.5)]:
   W=round(d*w);H=round(d*h);M=round(22*d) if k!=5 else 0
   bg=sk.GradientShader.MakeLinear([sk.Point(0,0),sk.Point(27*d,15*d)],[0xff041524,0xffdd9955,0xff4b4bff,0xff151830],None,sk.TileMode.kMirror)
   for idx,amt in [(0,0),(1.62,1),(4,.75)]:
    o=dict(shown=1 if k in (0,5) else 0,idx=idx,lift=amt,stretch=4.75*amt,press=amt,pull=(8*amt,-12*amt),morph=amt if k>3 else 0)
    result=draw(surface(W+M*2,H+M*2),glass(bg,W,H,M,d,kind=k,quality=q,rd=r*d,**o)).toarray(alphaType=sk.AlphaType.kPremul_AlphaType)
    assert np.all(result[:,:,:3]<=result[:,:,3:4])
    assert result[M+H//2,M+W//2,3]==255
    if M:assert result[0,0,3]==0
    count+=1
print(count,'glass render combinations passed')
