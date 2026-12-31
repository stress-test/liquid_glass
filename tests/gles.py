from egl import *
from pathlib import Path
import re
def transpile(text):
 src=re.sub(r'//[^\n]*|/\*[\s\S]*?\*/','',text)
 src=re.sub(r'\blayout\s*\(\s*color\s*\)\s*','',src)
 src=src.replace('uniform shader content;', 'uniform sampler2D content;')
 while 'content.eval(' in src:
  ahead,rest=src.split('content.eval(',1)
  n=1
  for i,a in enumerate(rest):
   n+=(a=='(')-(a==')')
   if not n:break
  src=ahead+'_agsl_eval(content, '+rest[:i]+', _u_content_size)'+rest[i+1:]
 src=re.sub(r'\b(?:half|float)([234])\b',r'vec\1',src)
 src=re.sub(r'\bhalf\b','float',src)
 src=src.replace('vec4 main(vec2 p)', 'vec4 _agsl_main(vec2 p)')
 return Path('tests/fragheader').read_text()+src+Path('tests/fragfooter').read_text()
C=c.c_char_p
def comp(src,kind):
 code=C(src.encode())
 shader=bind(gl,'glCreateShader',I,I)(kind)
 bind(gl,'glShaderSource',None,I,I,P,P)(shader,1,c.byref(code),None)
 bind(gl,'glCompileShader',None,I)(shader)
 ok=I();bind(gl,'glGetShaderiv',None,I,I,P)(shader,0x8b81,c.byref(ok))
 buf=c.create_string_buffer(8192);bind(gl,'glGetShaderInfoLog',None,I,I,P,P)(shader,8192,None,buf)
 assert ok.value,buf.value.decode()
 return shader
v=comp('#version 300 es\nprecision highp float; in vec2 pos; void main(){gl_Position=vec4(pos,0.0,1.0);}',0x8b31)
for fn in Path('src/shaders').glob('*.agsl'):
 f=comp(transpile(fn.read_text()),0x8b30)
 p=bind(gl,'glCreateProgram',I)()
 for sh in [f,v]:bind(gl,'glAttachShader',None,I,I)(p,sh)
 bind(gl,'glLinkProgram',None,I)(p)
 ok=I();bind(gl,'glGetProgramiv',None,I,I,P)(p,0x8b82,c.byref(ok))
 buf=c.create_string_buffer(8192);bind(gl,'glGetProgramInfoLog',None,I,I,P,P)(p,8192,None,buf)
 assert ok.value,buf.value.decode()
 print(fn,'Mochy GLES 3.0 syntax: compiled & linked')
