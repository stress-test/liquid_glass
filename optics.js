// The AGSL file is shared with the Android module. Adapt syntax and coordinates
// at runtime, keeping the optical calculations in the original source.
function fragment(source) {
  const body = source.replace(/layout\(color\)/g, '')
    .replace('uniform shader content;', '')
    .replace(/\b(?:half|float)([234])\b/g, 'vec$1')
    .replace(/\bhalf\b/g, 'float')
    .replaceAll('content.eval(', 'backdrop(')
    .replace('vec4 main(vec2 p)', 'vec4 glass(vec2 p)');
  return `#version 300 es
precision highp float;
uniform sampler2D scene;
uniform vec2 origin;
out vec4 result;
vec4 backdrop(vec2 p) {
  return texture(scene, (origin+p)/vec2(textureSize(scene,0)));
}
${body}
void main() { result = glass(vec2(gl_FragCoord.x, size.y-gl_FragCoord.y)); }`;
}

export function webgl(canvas, source) {
  const gl = canvas.getContext('webgl2', { antialias: false, depth: false, alpha: true });
  if (!gl) throw new Error('WebGL 2 unavailable');
  const program = gl.createProgram();
  function attach(kind, code) {
    const shader = gl.createShader(kind);
    gl.shaderSource(shader, code);
    gl.compileShader(shader);
    if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(shader));
    gl.attachShader(program, shader);
    gl.deleteShader(shader);
  }
  attach(gl.VERTEX_SHADER, `#version 300 es
  void main(){
    vec2 corner = vec2((gl_VertexID << 1) & 2, gl_VertexID & 2);
    gl_Position = vec4(corner * 2.0 - 1.0, 0.0, 1.0);
  }`);
  attach(gl.FRAGMENT_SHADER, fragment(source));
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(program));
  gl.useProgram(program);
  const loc = {};
  for(let i=0;i<gl.getProgramParameter(program,gl.ACTIVE_UNIFORMS);i++){
    const name = gl.getActiveUniform(program,i).name;
    loc[name] = gl.getUniformLocation(program,name);
  }
  gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());
  const tex = (key, v) => gl.texParameteri(gl.TEXTURE_2D, key, v);
  tex(gl.TEXTURE_MIN_FILTER,gl.LINEAR);
  tex(gl.TEXTURE_MAG_FILTER,gl.LINEAR);
  tex(gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);
  tex(gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
  gl.uniform1i(loc.scene,0);
  gl.uniform1f(loc.quality,1);
  gl.uniform1f(loc.edgeDepth,.90);
  gl.uniform1f(loc.glints,.85);
  gl.uniform1f(loc.sheetBend,1);
  gl.uniform4f(loc.accent,.33,.67,1,1);
  return {
    name:'WebGL 2',
    background(art) {
      gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,art);
    },
    draw({x,y,w,h,m,r,d,power,curve,color,press,dx,dy,circle}) {
      gl.viewport(0,0,w,h);
      gl.uniform2f(loc.origin,x,y);
      gl.uniform2f(loc.size,w,h);
      gl.uniform1f(loc.radius,r);
      gl.uniform1f(loc.margin,m);
      gl.uniform1f(loc.density,d);
      gl.uniform1f(loc.kind,circle ? 3 : 0);
      gl.uniform1f(loc.liquidness,power);
      gl.uniform1f(loc.curvature,curve);
      gl.uniform1f(loc.splitting,color);
      gl.uniform1f(loc.press,press);
      gl.uniform2f(loc.pull,dx,dy);
      gl.drawArrays(gl.TRIANGLES,0,3);
    }
  };
}

// A lower resolution CPU path for devices without WebGL 2. Only read the
// region covered by the lens and reuse the displacement map between drags.
export function software(canvas) {
  const ctx = canvas.getContext('2d');
  const sample = document.createElement('canvas').getContext('2d',{willReadFrequently:true});
  let art, map, previous, frame;
  return {
    name:'Canvas 2D',
    background(image) { art = image; },
    draw({x,y,w,h,m,r,power,curve,color}) {
      const k = Math.min(1,310/Math.max(w,h));
      const W = Math.round(w*k), H = Math.round(h*k);
      const key = [w,h,m,r,power,curve,color].join();
      if(previous !== key) {
        previous = key;
        sample.canvas.width=W; sample.canvas.height=H;
        frame=sample.createImageData(W,H);
        map=new Int32Array(W*H*4);
        const halfX=W/2-m*k, halfY=H/2-m*k, radius=r*k;
        const width=Math.min(halfX,halfY)*(.22+.42*curve);
        for(let j=0;j<H;j++) for(let i=0;i<W;i++){
          const a=i-W/2,b=j-H/2, u=Math.abs(a)-halfX+radius,v=Math.abs(b)-halfY+radius;
          const nx=Math.max(u,0),ny=Math.max(v,0),n=Math.hypot(nx,ny);
          const depth=radius-n-Math.min(Math.max(u,v),0);
          if(depth<0)continue;
          const edge=Math.max(0,1-depth/width);
          const bend=power*edge*edge*width*(1.65+curve);
          const offset=(j*W+i)*4;
          for(let ch=0;ch<3;ch++){
            const delta=bend+(ch-1)*color*edge*power*5;
            const ix=Math.round(i-power*.09*a-Math.sign(a)*(n?nx/n:+(u>v))*delta);
            const iy=Math.round(j-power*.09*b-Math.sign(b)*(n?ny/n:+(u<=v))*delta);
            map[offset+ch]=4*(Math.max(0,Math.min(iy,H-1))*W+Math.max(0,Math.min(ix,W-1)))+ch;
          }
          map[offset+3]=1+Math.round(10+52*edge**8);
        }
      }
      sample.clearRect(0,0,W,H);
      sample.drawImage(art,x,y,w,h,0,0,W,H);
      const pixels=sample.getImageData(0,0,W,H).data, dst=frame.data;
      for(let n=0;n<map.length;n+=4){
        if(!map[n+3])continue;
        for(let ch=0;ch<3;ch++) dst[n+ch]=pixels[map[n+ch]]*.94+map[n+3];
        dst[n+3]=255;
      }
      sample.putImageData(frame,0,0);
      ctx.clearRect(0,0,w,h);
      ctx.drawImage(sample.canvas,0,0,w,h);
    }
  };
}
