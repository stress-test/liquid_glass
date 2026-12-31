from runtime import *
stage=program("tests/stage.sksl")
import numpy as np
from zipfile import ZipFile
import runtime
z=ZipFile(archive)
cfg=json.loads(z.read('manifest.json'))
runtime.shader=sk.RuntimeEffect.MakeForShader(z.read(cfg['glass']['shader']).decode())
def source(phase):
 s=surface(1400,800)
 c=s.getCanvas()
 c.drawPaint(sk.Paint(Shader=effect(stage,size=[1400,800],phase=phase,grid=0.28)))
 return blur(s.makeImageSnapshot(),1.60)
bg=source(0.55)
changed=source(1.0)
def render(back=bg,k=0,quality=1,**opts):
 d=2
 w,h=[(700,122),(700,96),(840,132),(168,168),(440,270),(700,122)][k]
 m=42 if k!=5 else 0
 params=dict(shown=int(k==0 or k==5),idx=1.2,lift=0.8 if k in (0,5) else 0.0)
 params.update(opts)
 sh=glass(tex(back,-311,-245),w,h,m,d,kind=k,quality=quality,**params)
 out=draw(surface(w+2*m,h+2*m),sh)
 return out.toarray(alphaType=sk.AlphaType.kPremul_AlphaType)[m:m+h,m:m+w,:3].astype('float32')
def diff(a,b):
 return np.abs(a-b).mean()
for q in (0,1):
 for k in range(6):
  a=render(k=k,quality=q)
  b=render(changed,k=k,quality=q)
  c=render(k=k,quality=q)
  print('new texture',q,k,round(diff(a,b),3),'reverse',diff(c,a))
  if k!=5:assert diff(a,b)>1
  assert np.array_equal(a,c)
for k in [0,1,3]:
 for opt in ['curvature','edgeDepth','liquidness','glints','splitting','tintOpacity']:
  a=render(k=k,**{opt:0})
  b=render(k=k,**{opt:1})
  assert diff(a,b)>0.02,(k,opt,diff(a,b))
# Reuse one program, keep content fixed across a horizontal drag & reversal.
series=[render(idx=j/10,lift=1) for j in range(41)]
assert all(diff(a,b)>0.05 for a,b in zip(series,series[1:]))
assert all(np.array_equal(series[j],render(idx=j/10,lift=1)) for j in range(40,-1,-1))
assert diff(render(k=1,press=1,pull=[-9,7]),render(k=1,press=1,pull=[10,-5]))>1
# Moving artwork bends through the glass: with an orange upper half, the
# image arriving near the bottom rim should also be orange, across the axis.
s=surface(1400,800); c=s.getCanvas()
c.clear(0xff257be8); c.drawRect(sk.Rect.MakeWH(1400,245+42+84),sk.Paint(Color=0xffef5717))
p=render(s.makeImageSnapshot(),k=3)
red=lambda values:values[:,:,2]-values[:,:,0]
print('upper sky, lower sky and inverted rim (BGR red-blue)',*[red(p)[j:j+5,78:90].mean() for j in (36,110,158)])
assert red(p)[36:41,78:90].mean()>60 and red(p)[110:115,78:90].mean()<-60 and red(p)[158:163,78:90].mean()>50
print('live inputs, hold, sliders, repeatability and colour inversion passed')

# Isolate sheet travel from resize: vary morph on the same expanded mini.
# This exercises the shader in the ZIP, not Android gesture dispatch or opacity.
def sheet_frame(progress, quality, bend):
    shader = glass(tex(bg, -311, -130), 360, 520, 22, 1, kind=1, rd=38,
                   morph=progress, quality=quality, sheetBend=bend)
    return draw(surface(404, 564), shader).toarray().astype('float32')


stops = (0, .18, .5, .8, 1)
for quality in (0, 1):
    frames = {p: sheet_frame(p, quality, 1) for p in stops}
    for a, b in zip(stops, stops[1:]):
        assert diff(frames[a], frames[b]) > .02, (quality, a, b)
    for p in (*reversed(stops), .18, .5, .5, .18, 1, 0):
        assert np.array_equal(frames[p], sheet_frame(p, quality, 1)), (quality, p)
    # At zero the host stops sending morph. A fresh run must match the old fallback.
    off = sheet_frame(0, quality, 0)
    assert diff(off, frames[.5]) > .02
    assert np.array_equal(off, sheet_frame(0, quality, 0))
print('Sheet morph: 5 stops, hold, reversal, jumps and zero bend passed at both qualities')
