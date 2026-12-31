from pathlib import Path
import json,os,math,skia as sk
if os.environ.get('RASTER','0')=='0':
 import egl
 gpu=sk.GrDirectContext.MakeGL(sk.GrGLInterface.MakeEGL())
 assert gpu is not None
else:gpu=None
def surface(w,h):
 w,h=int(w),int(h)
 if gpu is not None:
  return sk.Surface.MakeRenderTarget(gpu,sk.Budgeted.kNo,sk.ImageInfo.MakeN32Premul(w,h))
 return sk.Surface(w,h)
def program(name):
 return sk.RuntimeEffect.MakeForShader(Path(name).read_text())
manifest=json.loads(Path('src/manifest.json').read_text())
settings={x['key']:x['default'] for x in manifest['settings']}
values={k:settings[v[1:]] for k,v in manifest['glass']['uniforms'].items()}
shader=program('src/shaders/liquid_glass.agsl')

def effect(eff,child=None,**vals):
 b=sk.RuntimeShaderBuilder(eff)
 for u in eff.uniforms():
  v=vals[u.name]
  if isinstance(v,(list,tuple)):v=list(map(float,v))
  else:v=float(v)
  b.setUniform(u.name,v)
 if child is not None:b.setChild('content',child)
 sh=b.makeShader()
 assert sh
 return sh
def rgba(col):
 return [((col>>i)&255)/255 for i in (16,8,0,24)]
def glass(child,w,h,m,dp,kind=0,rd=None,idx=0,lift=0,shown=0,stretch=0,quality=1,press=0,pull=(0,0),morph=0,**kwargs):
 gap=14*dp
 tw=(w-gap*2)/5
 dx=m+gap+tw*idx
 pill=[dx+2*dp,m+8*dp,dx+tw-2*dp+stretch*dp,h+m-8*dp] if shown else [0]*4
 opts=dict(size=[w+2*m,h+2*m],margin=m,radius=min(w,h)*.5 if rd is None else rd,density=dp,quality=quality,kind=kind,
     chrome=rgba(0xFF000000),accent=rgba(int('FF'+settings['accent'][1:],16)),pill=pill,pillShown=shown,pillLift=lift,tabRow=[gap+m+.5*tw,tw],
     press=press,pull=[u*dp for u in pull],morph=morph,**values)

 opts.update(kwargs)
 return effect(shader,child,**opts)
def tex(img,x=0,y=0):
 return img.makeShader(sk.TileMode.kClamp,sk.TileMode.kClamp,sk.SamplingOptions(sk.FilterMode.kLinear),sk.Matrix.Translate(x,y))
def draw(s,shader):
 s.getCanvas().drawPaint(sk.Paint(Shader=shader,BlendMode=sk.BlendMode.kSrc))
 return s.makeImageSnapshot()
def save(im,name):
 im.save(str(name),sk.kPNG)
def blur(im,r):
 if r<=0.5:return im
 s=surface(im.width(),im.height());s.getCanvas().clear(0)
 s.getCanvas().drawImage(im,0,0,sk.SamplingOptions(),sk.Paint(ImageFilter=sk.ImageFilters.Blur(r,r,sk.TileMode.kClamp)))
 return s.makeImageSnapshot()

archive=Path('dist')/('Liquid-glass-'+manifest['version']+'.mochyymodule.zip')
