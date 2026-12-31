import os
os.environ['EGL_PLATFORM']='surfaceless'
import ctypes as c
lib=c.CDLL('libEGL.so.1')
gl=c.CDLL('libGLESv2.so.2')
P,I=c.c_void_p,c.c_int
def bind(l,name,t,*arg):
 f=getattr(l,name)
 f.argtypes=arg
 f.restype=t
 return f
def arr(*x):return (I*len(x))(*x)
def init():
 d=bind(lib,'eglGetDisplay',P,P)(None)
 assert bind(lib,'eglInitialize',I,P,P,P)(d,None,None)
 assert bind(lib,'eglBindAPI',I,I)(0x30a0)
 config=P()
 n=I()
 assert bind(lib,'eglChooseConfig',I,P,P,P,I,P)(d,arr(0x3033,1,0x3040,0x40,0x3024,8,0x3023,8,0x3022,8,0x3021,8,0x3038),c.byref(config),1,c.byref(n))
 assert n.value>0
 surf=bind(lib,'eglCreatePbufferSurface',P,P,P,P)(d,config,arr(0x3057,16,0x3056,16,0x3038))
 ctx=bind(lib,'eglCreateContext',P,P,P,P,P)(d,config,None,arr(0x3098,3,0x3038))
 assert ctx and surf and bind(lib,'eglMakeCurrent',I,P,P,P,P)(d,surf,surf,ctx)
 print(bind(gl,'glGetString',c.c_char_p,I)(0x1F01),bind(gl,'glGetString',c.c_char_p,I)(0x1F02),flush=True)
 return (d,surf,ctx)
e=init()
if __name__=='__main__':
 import skia
 ctx=skia.GrDirectContext.MakeGL(skia.GrGLInterface.MakeEGL())
 print(ctx)
 if ctx:print(skia.Surface.MakeRenderTarget(ctx,skia.Budgeted.kNo,skia.ImageInfo.MakeN32Premul(640,480)))
