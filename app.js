import { webgl, software } from './optics.js';

const $ = selector => document.querySelector(selector);
const surface = $('#surface'), lens = $('#lens'), art = $('#art'), ctx = art.getContext('2d',{alpha:false});
const backgrounds = Array.from(document.querySelectorAll('[data-bg]'));
const shapes = Array.from(document.querySelectorAll('[data-shape]'));
const sliders = Array.from(document.querySelectorAll('input[type=range]'));
const params = {};
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const limit = (v, min, max) => Math.max(min, Math.min(max, v));
let glass = $('#glass'), renderer, backdrop = backgrounds[0].querySelector('img');
let W, H, density, size, shape = 'circle', moving = !reduced.matches, letters = true;
let cx=.54, cy=.54, press=0, dx=0, dy=0, drag=null;
let raf=0, dirty=true, lastFrame=0, lastScene=0, phase=0;
let uploadedURL;

function request() {
  if (!raf && renderer && !document.hidden) raf=requestAnimationFrame(draw);
}
function invalidate() {
  dirty=true;
  request();
}

function geometry() {
  const relative=Math.min(W,H)*params.scale;
  const pill=shape==='pill', circle=shape==='circle';
  const w=Math.round(pill ? Math.min(W*.92,relative*1.55) : relative);
  const h=Math.round(pill ? relative*.64 : relative);
  const r=shape==='square' ? Math.round(h*.26) : Math.min(w,h)*.5;
  const m=Math.ceil(density*14);
  const x=Math.round(limit(cx*W-w*.5,2,W-w-2));
  const y=Math.round(limit(cy*H-h*.5,2,H-h-2));
  cx=(x+w*.5)/W; cy=(y+h*.5)/H;
  size={x:x-m, y:y-m, w:w+2*m, h:h+2*m, r,m,circle,d:density};
  lens.style.transform='translate3d('+x/density+'px,'+y/density+'px,0)';
  lens.style.width=w/density+'px';
  lens.style.height=h/density+'px';
  lens.style.borderRadius=r/density+'px';
  if(glass.width!==size.w || glass.height!==size.h) {
    glass.width=size.w; glass.height=size.h;
    glass.style.width=size.w/density+'px';
    glass.style.height=size.h/density+'px';
    glass.style.left=glass.style.top=-m/density+'px';
  }
}
function resize(){
  const rect=surface.getBoundingClientRect();
  density=Math.min(devicePixelRatio||1,2,1600/Math.max(1,rect.width,rect.height));
  W=art.width=Math.max(1,Math.round(rect.width*density));
  H=art.height=Math.max(1,Math.round(rect.height*density));
  geometry();
  invalidate();
}

function scene(){
  ctx.fillStyle='#101428';
  ctx.fillRect(0,0,W,H);
  if(backdrop.naturalWidth) {
    const s=Math.max(W/backdrop.naturalWidth,H/backdrop.naturalHeight)*1.12;
    const w=s*backdrop.naturalWidth,h=s*backdrop.naturalHeight;
    const offsetX=.5 + .44*Math.sin(phase*.44);
    const offsetY=.5 + .4*Math.sin(phase*.31);
    ctx.drawImage(backdrop,(W-w)*offsetX,(H-h)*offsetY,w,h);
  }
  if(letters) {
    ctx.save();
    ctx.textAlign='center';ctx.textBaseline='middle';
    ctx.fillStyle='#fff';
    const fontSize=Math.min(W*.145,H*.24);
    ctx.font='700 '+fontSize+'px Arial, sans-serif';
    ctx.letterSpacing=-fontSize*.068+'px';
    ctx.fillText('Liquid Glass',W*.5-fontSize*.03,H*.504,W*.88);
    ctx.restore();
  }
  renderer.background(art);
}

function draw(now){
  raf=0;
  const delta=Math.min(50,now-lastFrame);
  lastFrame=now;
  if(moving) phase+=delta*.001;
  if(dirty || (moving && now-lastScene>1000/(renderer.name==='WebGL 2'?30:18))) {
    scene();
    dirty=false;
    lastScene=now;
  } else if(!drag && !press && !dx && !dy && moving && !changed) {
    request(); return;
  }
  changed=false;
  const damp=Math.exp(-delta/85);
  press=drag ? 1 : press*damp;
  dx*=damp;dy*=damp;
  if(press<.005)press=0;
  if(Math.abs(dx)<.1)dx=0;
  if(Math.abs(dy)<.1)dy=0;
  renderer.draw({...size,...params,press,dx,dy});
  if(moving || (!drag && (press || dx || dy)))request();
}
let changed=false;
function updateLens(){
  geometry();changed=true;request();
}
function point(e){
  const rect=surface.getBoundingClientRect();
  return [(e.clientX-rect.left)/rect.width,(e.clientY-rect.top)/rect.height];
}
surface.addEventListener('pointerdown',e=>{
  if(!size||drag||e.button!==0)return;
  const [x,y]=point(e);
  const inside=Math.abs(x-cx)*W<(size.w-2*size.m)/2 && Math.abs(y-cy)*H<(size.h-2*size.m)/2;
  drag={id:e.pointerId,ox:inside?cx-x:0,oy:inside?cy-y:0};
  surface.setPointerCapture(e.pointerId);
  surface.classList.add('used');
  cx=x+drag.ox;cy=y+drag.oy;
  updateLens();
});
surface.addEventListener('pointermove',e=>{
  if(e.pointerId!==drag?.id)return;
  const [x,y]=point(e);
  if(!reduced.matches) {
    dx=limit((x+drag.ox-cx)*W*1.5,-40*density,40*density);
    dy=limit((y+drag.oy-cy)*H*1.5,-40*density,40*density);
  }
  cx=x+drag.ox;cy=y+drag.oy;
  updateLens();
});
function release(e){
  if(drag?.id===e.pointerId){ drag=null;changed=true;request(); }
}
for(const event of ['pointerup','pointercancel','lostpointercapture']) surface.addEventListener(event,release);
surface.addEventListener('keydown',e=>{
  const move={ArrowUp:[0,-1],ArrowDown:[0,1],ArrowLeft:[-1,0],ArrowRight:[1,0]}[e.key];
  if(!move)return;
  e.preventDefault();
  const step=(e.shiftKey?36:10)*density;
  cx+=move[0]*step/W;cy+=move[1]*step/H;
  surface.classList.add('used');updateLens();
});

function highlight(buttons,selected) {
  for(const b of buttons)b.setAttribute('aria-pressed',String(b===selected));
}
function choose(button,image){
  highlight(backgrounds,button);
  backdrop=image;
  invalidate();
}
for(const b of backgrounds) {
  if(b.id==='custom')continue;
  const image=b.querySelector('img');
  image.onload=invalidate;
  b.onclick=()=>choose(b,image);
}
$('#custom').onclick=()=>$('#file').click();
$('#file').onchange=async function(){
  const file=this.files[0];
  if(!file)return;
  this.value='';
  if(!['image/png','image/jpeg','image/webp','image/avif'].includes(file.type)||file.size>20*1024**2){
    $('#message').textContent='Hãy chọn ảnh PNG, JPG, WebP hoặc AVIF tối đa 20 MB.';return;
  }
  const url=URL.createObjectURL(file),image=new Image();
  image.src=url;
  try{
    await image.decode();
    if(uploadedURL)URL.revokeObjectURL(uploadedURL);
    uploadedURL=url;
    $('#message').textContent='';
    $('#thumb').style.backgroundImage='url('+url+')';
    choose($('#custom'),image);
  }catch{
    URL.revokeObjectURL(url);
    $('#message').textContent='Không đọc được ảnh. Hãy thử ảnh JPG hoặc PNG khác.';
  }
};
for(const b of shapes)b.onclick=()=>{
  shape=b.dataset.shape;highlight(shapes,b);updateLens();
};
function read(input){
  const value=Number(input.value);
  params[input.id]=value/100;
  input.parentElement.querySelector('output').textContent=value+'%';
  input.style.setProperty('--v',100*(value-input.min)/(input.max-input.min)+'%');
}
for(const input of sliders){
  read(input);
  input.oninput=()=>{read(input);updateLens()};
}
function labelButton(button,text){
  button.title=text;
  button.setAttribute('aria-label',text);
}
function motion(on){
  moving=on;
  $('#motion').classList.toggle('paused',!on);
  labelButton($('#motion'),on?'Dừng chuyển động nền':'Chạy chuyển động nền');
  request();
}
motion(moving);
$('#motion').onclick=()=>motion(!moving);
reduced.addEventListener('change',()=>motion(!reduced.matches));
$('#letters').onclick=()=>{
  letters=!letters;
  $('#letters').setAttribute('aria-pressed',String(letters));
  invalidate();
};
function expand(on){
  document.body.classList.toggle('wide',on);
  document.querySelector('aside').inert=on;
  document.querySelector('header').inert=on;
  document.querySelector('footer').inert=on;
  labelButton($('#expand'),on?'Thu nhỏ':'Mở rộng');
  resize();
}
$('#expand').onclick=()=>expand(!document.body.classList.contains('wide'));
document.addEventListener('keydown',event=>{
  if(event.key==='Escape'&&document.body.classList.contains('wide'))expand(false);
});
$('#reset').onclick=()=>{
  for(const input of sliders){input.value=input.defaultValue;read(input)}
  cx=.54;cy=.54;phase=press=dx=dy=0;
  shape='circle';highlight(shapes,shapes[0]);letters=true;
  $('#letters').setAttribute('aria-pressed','true');
  surface.classList.remove('used');
  if(uploadedURL)URL.revokeObjectURL(uploadedURL);
  uploadedURL=null;
  $('#thumb').style.backgroundImage='';
  $('#message').textContent='';
  choose(backgrounds[0],backgrounds[0].querySelector('img'));
  motion(!reduced.matches);updateLens();
};
document.addEventListener('visibilitychange',()=>{
  if(document.hidden){cancelAnimationFrame(raf);raf=0}
  else invalidate();
});
function fallback(){
  const next=glass.cloneNode(false);
  glass.replaceWith(next);
  glass=next;
  renderer=software(glass);
  $('#engine').textContent=renderer.name;
  invalidate();
}
try{
  const response=await fetch('./liquid_glass.agsl');
  if(!response.ok)throw new Error('Shader '+response.status);
  renderer=webgl(glass,await response.text());
  glass.addEventListener('webglcontextlost',fallback,{once:true});
  $('#engine').textContent=renderer.name;
}catch(error){
  console.warn('Canvas 2D fallback',error);
  fallback();
}
new ResizeObserver(resize).observe(surface);
resize();
