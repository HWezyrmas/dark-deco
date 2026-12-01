# Dark Deco water: exact recipe (for the Godot port)

This is how the water in `proto/water/` (live: https://hwezyrmas.github.io/dark-deco/proto/water/) is built, step by step, so it can be replicated exactly in Godot. The web file is the reference: when in doubt, read `proto/water/index.html` and match it. Hamza signed off on this look on 1-2 Dec 2026 ("realistic but pixelated"). The scene test (`proto/scene/`) reuses the same engine with up to 4 roofs.

**Tell Hamza before you start if anything below needs something from him.** Nothing does today: the texture (`proto/water/water.png`), the effect sheets (`proto/water/fx/`, `proto/scene/fx/`) and every number are in the repo.

## 1. The idea in one paragraph

The light is computed realistically, one value per **game pixel**, then snapped to a small palette with ordered dithering. A WebGL fragment shader shades every water pixel from: a ripple height field (a small CPU wave simulation that taps, rain and waves poke) plus procedural waves, giving a surface normal; that normal refracts Hamza's water texture and anything under the surface, distorts a reflection of everything above the water, decides the Fresnel mix, and makes light streaks from each lamp glint where the waves tilt toward the viewer. Shallow water near walls is lighter, foam forms on steep ripples and along walls, then a 4x4 Bayer dither and a palette lookup make it pixel art. Everything not water (sky, roofs, props, effects, rain) is drawn on canvases above it.

## 2. Coordinates and resolution

- Game pixels: the view is **345 game px across the short side** (same as the game, `ZOOMV`). `PX = min(screenW, screenH) / 345` screen points per game px. `VW = ceil(screenW/PX)`, `VH = ceil(screenH/PX)`.
- The **water is rendered at exactly VW x VH** (one fragment per game pixel) and upscaled with nearest filtering. This is what makes it pixel art; never render the water at screen resolution.
- Sprites/props above it render at `Q` = 2 canvas px per game px on 2x/3x phones (1 at low quality), like the game.
- World (test scene): 560 x 980 game px, horizon `HOR` = 120 (sky above, water below). Camera offset `ox = round(VW/2 - cam.x)`, `oy = round(VH/2 - cam.y)`; screen game pixel `p` = world `w` + (ox, oy). Offsets are whole game pixels.

## 3. Layers (bottom to top)

1. **Water** (GL, VW x VH): the shader in section 6. Above the horizon it outputs a flat dark colour (covered by the sky anyway).
2. **Still scene** (`#stat`, Q res): sky gradient, moon, parallax skyline, roofs (tiled `floor/roof.png`, gold 1 px trim, front wall "face" 30 px tall with lit windows), props. **Redrawn only when the camera offset or a roof object changes.** Water shows wherever this layer is transparent.
3. **Fog** (second GL canvas, VW x VH): the `pfx/fog.webp` sheet (160x90 frames, 90 frames, fd .132 s) drawn "cover" over the screen at alpha .3, linear filtered. Its own tiny pass is cheaper than a full-screen 2D draw.
4. **Moving things** (`#top`, Q res, cleared each frame): stars, the bobbing tops of sunk props, PixelFX sprites, foam flecks, rain, lightning flash.

Godot: water = a `ColorRect`/`Sprite2D` with the shader inside a `SubViewport` of VW x VH (nearest, no filter) scaled up; the still scene and moving things are normal 2D nodes in a pixel-snapped viewport at Q; reflection and under layers are two more `SubViewport`s (section 5) whose textures feed the shader.

## 4. Ripple simulation (CPU)

A height field at **2 game px per cell** over the whole world (280 x 490 cells), anchored to the world, not the screen. Classic two-buffer wave equation with damping .984, stepped at a fixed **60 Hz** (at most 3 steps per frame). Cells inside roofs/walls (and around sunk props, an ellipse of radius .3 x prop height squashed 2:1) are walls held at 0, so ripples bounce off walls. `poke` pushes a cosine-shaped dent.

```js
const CS=2,GW=WW/CS,GH=WH/CS;let HA=new Float32Array(GW*GH),HB=new Float32Array(GW*GH);const WALL=new Uint8Array(GW*GH),H8=new Uint8Array(GW*GH);
for(let y=0;y<GH;y++)for(let x=0;x<GW;x++){const wx=x*CS+1,wy=y*CS+1;if(wy<HOR||(wx>ROOF.x&&wx<ROOF.x+ROOF.w&&wy>ROOF.y&&wy<ROOF.y+ROOF.h+FACE))WALL[y*GW+x]=1;for(const [,px,py,h] of SUNKP)if(Math.hypot(wx-px,(wy-py)*2)<h*.3)WALL[y*GW+x]=1}
function simStep(){const a=HA,b=HB;for(let y=1;y<GH-1;y++){let i=y*GW+1;for(let x=1;x<GW-1;x++,i++){if(WALL[i]){b[i]=0;continue}b[i]=((a[i-1]+a[i+1]+a[i-GW]+a[i+GW])*.5-b[i])*.984}}HA=b;HB=a}
function poke(wx,wy,amp,r){const cx=wx/CS,cy=wy/CS,R=Math.max(1,r/CS);for(let y=Math.max(1,Math.floor(cy-R));y<Math.min(GH-1,cy+R+1);y++)for(let x=Math.max(1,Math.floor(cx-R));x<Math.min(GW-1,cx+R+1);x++){const d=Math.hypot(x-cx,y-cy);if(d<=R){const i=y*GW+x;if(!WALL[i])HA[i]-=amp*(.5+.5*Math.cos(Math.PI*d/R))}}}
```

Upload: only on frames where the sim stepped, convert to bytes `128 + h*48` (clamped) and upload as a single-channel texture (LUMINANCE, **linear** filtered, clamp). In Godot use an `Image` (FORMAT_L8) + `ImageTexture.update()`, or do the sim in a compute/ping-pong viewport if CPU is tight.

```js
if(n){for(let i=0;i<H8.length;i++){const v=128+HA[i]*48;H8[i]=v<0?0:v>255?255:v}
  gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,T_H);gl.texImage2D(gl.TEXTURE_2D,0,gl.LUMINANCE,GW,GH,0,gl.LUMINANCE,gl.UNSIGNED_BYTE,H8)}
```

What pokes it (amplitude, radius in game px):
- Tap splash: `poke(x,y,2.6,8)` + PixelFX `splash` at scale .8. Drops: 6 pokes `(1.4,3)` 110 ms apart within 36x20 px. Geyser: `(4,12)` then `(3.5,14)` 1.6 s later. Wave: 7 pokes `(2,6)` 9 px apart in a row.
- Rain: every near drop that lands on water `poke(x,y,.7,2)`.
- Wave crash against a roof face every 3.5-6.5 s (1.6-4.6 s when Rough): PixelFX `wave` at scale .4 + 5 pokes `(1.6,5)`.
- A stray drip at a random spot: probability `dt*(waveLevel+1)*.5` per frame, `poke(x,y,.6,3)`.

```js
function tapAt(wx,wy){if(wy<HOR+4||inRoof(wx,wy))return;const k=S.tap;
  if(k==='splash'){splashSnd(false);fx('splash',wx,wy,.8);poke(wx,wy,2.6,8)}
  else if(k==='drop'){for(let i=0;i<6;i++)setTimeout(()=>{splashSnd(false);const x=wx+(rnd()-.5)*36,y=wy+(rnd()-.5)*20;if(!inRoof(x,y)){poke(x,y,1.4,3);hits.push({x,y,t:0})}},i*110)}
  else if(k==='geyser'){splashSnd(true);setTimeout(()=>splashSnd(true),1500);fx('geyser',wx,wy,.6);poke(wx,wy,4,12);setTimeout(()=>poke(wx,wy,3.5,14),1600)}
  else if(k==='whirl'){const s=fx('whirl',wx,wy,.7,false,.85,true);if(s){s.life=8;s.fade=1}poke(wx,wy,1.5,8)}
  else if(k==='wave'){splashSnd(true);fx('wave',wx,wy,.55,rnd()<.5);for(let i=-3;i<=3;i++)poke(wx+i*9,wy,2,6)}}
```

## 5. Reflection and under-surface layers (game resolution)

Both are VW x VH canvases redrawn **only when the camera moves** (or reflections are toggled), then uploaded as textures (nearest, clamp).

- **REFL**: everything that should reflect, mirrored about its own waterline: the moon and skyline flipped about the horizon; each roof's front wall flipped about the wall's bottom edge, plus the props standing within 30 px of the roof's front edge (flipped with it); the visible top 55% of each sunk prop flipped about its waterline. Transparent elsewhere (the shader falls back to a sky colour).
- **UNDER**: what is below the surface: the sunk roof (tiled roof texture with gold 1 px border), a 12 px strip of each wall continuing below the waterline at alpha .55, and the lower 45% of each sunk prop.

```js
function drawRefl(ox,oy){const g=rg;g.clearRect(0,0,VW,VH);if(!S.refl)return;const hor=HOR+oy;
  g.save();g.translate(0,2*hor);g.scale(1,-1);moon(g,ox,oy,1);skyline(g,ox,oy,1);g.restore();
  const by=ROOF.y+ROOF.h+FACE+oy;g.save();g.translate(0,2*by);g.scale(1,-1);g.drawImage(FACEC,ROOF.x+ox,by-FACE);
  for(const [k,px,py,h] of PROPS)if(py>ROOF.y+ROOF.h-30){const P=PS1[k+h];if(P)g.drawImage(P,Math.round(px+ox-P.width/2),Math.round(py+oy-P.height))}g.restore();
  for(const [k,px,py,h] of SUNKP){const P=PS1[k+h];if(!P)continue;const wl=py+oy,show=Math.round(P.height*.55);g.save();g.translate(0,2*wl);g.scale(1,-1);g.drawImage(P,0,0,P.width,show,Math.round(px+ox-P.width/2),wl-show,P.width,show);g.restore()}}
function drawUnder(ox,oy){const g=ug;g.clearRect(0,0,VW,VH);
  if(IM.roof){g.save();g.translate(SUNK.x+ox,SUNK.y+oy);g.fillStyle=g.createPattern(IM.roof,'repeat');g.fillRect(0,0,SUNK.w,SUNK.h);g.fillStyle='#c9a24a';g.fillRect(0,0,SUNK.w,1);g.fillRect(0,0,1,SUNK.h);g.fillRect(SUNK.w-1,0,1,SUNK.h);g.fillRect(0,SUNK.h-1,SUNK.w,1);g.restore()}
  g.globalAlpha=.55;g.drawImage(FACEC,0,FACE-10,ROOF.w,10,ROOF.x+ox,ROOF.y+ROOF.h+FACE+oy,ROOF.w,12);g.globalAlpha=1;   // the wall going down
  for(const [k,px,py,h] of SUNKP){const P=PS1[k+h];if(!P)continue;const show=Math.round(P.height*.55);g.drawImage(P,0,show,P.width,P.height-show,Math.round(px+ox-P.width/2),py+oy,P.width,P.height-show)}}
```

## 6. The water shader (exact GLSL, WebGL 1)

Uniforms: `uRes` = (VW,VH); `uOff` = (ox,oy); `uHS` = world size (560,980); `uT` = wave clock (advances at the Calm/Waves/Rough speed, so switching does not jump); `uFlash` lightning 0-1; `uWave` amplitude; `uHor` = HOR+oy; `uNL` lights used; `uRefl` 0/1; `uIsl` roof box (centre xy, half size zw, world coords, wall included; the scene test passes up to 4 in an array). Textures: `uRefl0` REFL, `uUnder` UNDER, `uAlb` water.png (256 px, **nearest, repeat**), `uH` height field, `uLut` palette lookup (section 7). `uL[i]` = (x, waterline y, width, length) in screen game px, `uLC[i]` = colour x strength x (1 + 1.5 x flash).

Water levels: Calm `a=.5, s=.7`; Waves `a=1, s=1`; Rough `a=1.8, s=1.5` (`uWave = a`, the clock advances by `dt*s`).

```glsl
precision highp float;
uniform vec2 uRes,uOff,uHS;uniform float uT,uFlash,uWave,uHor,uNL,uRefl;uniform vec4 uIsl;
uniform sampler2D uRefl0,uUnder,uAlb,uH,uLut;uniform vec3 uPal[20];uniform vec4 uL[16];uniform vec3 uLC[16];
float bay2(vec2 a){a=floor(a);return fract(dot(a,vec2(.5,a.y*.75)));}
float bayer(vec2 a){return bay2(.5*a)*.25+bay2(a);}
float hash(vec2 p){vec3 p3=fract(vec3(p.xyx)*.1031);p3+=dot(p3,p3.yzx+33.33);return fract((p3.x+p3.y)*p3.z);}   // arithmetic hash: no sin, much cheaper on phones
float vnoise(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y);}
vec2 waves(vec2 w,float t){vec2 g=vec2(0.);w.y*=1.6;   // squash: we look at the water at an angle
  vec4 D[5];D[0]=vec4(.92,.38,.11,1.6);D[1]=vec4(-.55,.83,.17,2.1);D[2]=vec4(.2,-.98,.29,2.9);D[3]=vec4(-.85,-.5,.47,3.7);D[4]=vec4(.62,.78,.73,5.2);
  for(int i=0;i<5;i++){float ph=dot(D[i].xy,w)*D[i].z+t*D[i].w;g+=D[i].xy*cos(ph)/(1.+float(i)*.6);}
  g+=vec2(vnoise(w*.08+vec2(t*.35,0.))-.5,vnoise(w*.08+vec2(0.,t*.3)+7.)-.5)*1.2;return g;}
float sdBox(vec2 p,vec2 c,vec2 h){vec2 d=abs(p-c)-h;return length(max(d,0.))+min(max(d.x,d.y),0.);}
void main(){vec2 p=vec2(gl_FragCoord.x,uRes.y-gl_FragCoord.y);
  if(p.y<uHor){gl_FragColor=vec4(uPal[0],1.);return;}
  vec2 w=p-uOff;float t=uT;vec2 res=uRes;
  // surface normal: ripple height field + procedural waves
  vec2 hu=w/uHS;vec2 ex=vec2(2./uHS.x,0.),ey=vec2(0.,2./uHS.y);float hc=texture2D(uH,hu).r-.5;
  vec2 nH=vec2(texture2D(uH,hu+ex).r-texture2D(uH,hu-ex).r,texture2D(uH,hu+ey).r-texture2D(uH,hu-ey).r)*4.;
  vec2 nW=waves(w,t)*uWave*.12;vec2 n=nW+nH;
  float far=clamp(1.-(p.y-uHor)/(res.y*.8),0.,1.);
  float fres=clamp(mix(.22,.85,far*far)-n.y*.45,0.,.95);
  // shallow water by the island
  float dI=sdBox(w,uIsl.xy,uIsl.zw);float shallow=1.-smoothstep(0.,26.,dI);
  // body colour: Hamza's texture, refracted and drifting with the current
  vec3 alb=texture2D(uAlb,(w+n*6.+vec2(-t*3.2,t*1.1))/256.).rgb;
  alb=mix(alb*.8,alb*1.2+vec3(.03,.04,.06),shallow*.7);
  // under the surface: refracted, with caustics
  vec4 un=texture2D(uUnder,(p+n*4.)/res);
  float cz=vnoise(w*.21+n*2.+vec2(t*.9,t*.5))+vnoise(w*.33-vec2(t*.7,-t*.6));float caus=pow(1.-abs(cz-1.),8.);
  alb=mix(alb,un.rgb*(.85+caus*1.3)+vec3(.02,.02,.05),un.a*.75);
  // reflection, broken up by the waves; the sky colour where nothing is reflected
  vec4 rf=texture2D(uRefl0,(p+n*vec2(6.,10.))/res);rf*=uRefl;
  vec3 skyc=mix(vec3(.24,.15,.33),vec3(.07,.06,.15),clamp((p.y-uHor)/160.,0.,1.));
  vec3 col=mix(alb,mix(skyc,rf.rgb,rf.a),fres);
  // light streaks: each light lays a broken column toward the viewer, glinting where the waves tilt toward it
  float sp=pow(clamp(.4-nW.y*2.2-nH.y*3.+.6*(vnoise(w*vec2(.5,1.4)+vec2(0.,t*2.))-.5),0.,1.),2.);
  for(int i=0;i<16;i++){if(float(i)>=uNL)break;vec4 L=uL[i];vec2 d=p-L.xy;
    if(d.y>-1.&&d.y<L.w*6.){float wd=L.z*(1.+max(d.y,0.)*.03);float dx=(d.x+n.x*5.)/wd;if(abs(dx)<3.){float s=exp(-dx*dx-max(d.y,0.)/L.w);col+=uLC[i]*s*(.08+2.2*sp);}}}
  // foam: steep ripples and the lapping strip along the walls
  float fl=.5+.5*sin(w.x*.55+t*3.)*sin(w.y*.8-t*2.4);
  float foam=smoothstep(.07,.2,abs(hc))*.8+(1.-smoothstep(0.,4.+3.*fl,dI))*(.4+.6*fl);
  col=mix(col,vec3(.98,.9,.75),clamp(foam,0.,1.)*.8);
  col+=uFlash*vec3(.35,.3,.55)*(.3+fres);
  col*=1.-.35*smoothstep(.45,1.05,length((p/res-.5)*vec2(1.,1.3))*1.4);   // vignette
  // pixel art: Bayer dither, then the nearest palette colour
  vec3 c=floor(clamp(col+(bayer(p)-.5)*.09,0.,1.)*63.+.5);float b=c.b;
  gl_FragColor=vec4(texture2D(uLut,(vec2(mod(b,8.),floor(b/8.))*64.+c.rg+.5)/512.).rgb,1.);}
```

Step by step, so each part can be checked:
1. **Normal** = height-field gradient (central differences 1 cell apart, x4) + procedural waves (5 directional cosines with the y axis squashed 1.6 because we look at the water at an angle, plus a slow value-noise wobble), waves scaled by `uWave*.12`.
2. **Fresnel**: `far` = 1 at the horizon to 0 at 80% of the screen height; reflectivity `mix(.22,.85,far^2) - n.y*.45`, clamped to .95. Near the camera you see into the water, far away you see the reflection.
3. **Shallows**: signed distance to the roof box; within 26 px the water lightens.
4. **Body colour**: Hamza's texture sampled at `(w + n*6 + drift)/256`, drift = (-3.2t, 1.1t): refracted and flowing.
5. **Under**: UNDER sampled with a refraction offset `n*4`, lit by caustics (two value noises, `pow(1-|cz-1|,8)`), mixed in at .75 x its alpha.
6. **Reflection**: REFL sampled at `p + n*(6,10)` (more vertical smear); where empty, a sky colour from purple near the horizon to near-black.
7. **Light streaks**: each light lays a column toward the viewer from its waterline: width grows 3% per px of distance, falls off as `exp(-dx^2 - dy/length)`, and is multiplied by a sparkle term from the wave slope plus stretched noise. Pixels more than 3 widths sideways or 6 lengths down skip the maths (no visible change, big saving).
8. **Foam**: where the ripple height is steep, plus a lapping 4-7 px band along walls that pulses with two sines.
9. **Lightning** adds a violet lift; a soft **vignette** darkens the corners.
10. **Pixel art**: add a 4x4 Bayer dither of +-.045, quantize to 64 levels per channel, and look up the nearest palette colour in the LUT.

Godot notes: the shader ports almost line for line to a `canvas_item` shader (`gl_FragCoord` -> `FRAGCOORD` in the SubViewport, `texture2D` -> `texture`, use `filter_nearest`/`repeat_enable` hints matching the filters above, `hint_default_black`). Keep it one pass.

## 7. Palette and the lookup texture

20 colours: the 12 dominant colours of Hamza's texture (k-means) + night blues, moon white, neon pink and cyan, so reflected lights keep their hue:

```js
const PAL=['#11112d','#1a1637','#261c41','#37214a','#4e2b53','#703c4a','#aa634b','#c2724a','#d88852','#eca767','#f6cd8a','#fbebc2',
  '#232450','#3e3a72','#7a6aa8','#e8e4ff','#9a2f7a','#ff4fd8','#24708c','#4ff0ff'];
```

The nearest colour is found with a weighted distance (R x.9, G x1.2, B x.8). Instead of testing 20 colours per pixel, a **512 x 512 lookup texture** is built once: 64 x 64 x 64 RGB cells laid out as 8 x 8 tiles of 64 x 64 (tile = blue level, x = red, y = green). The shader indexes it with the quantized colour (nearest, clamp):

```js
{const PV=PAL.map(h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)));const lut=new Uint8Array(512*512*4);
  for(let b=0;b<64;b++)for(let g=0;g<64;g++)for(let r=0;r<64;r++){const cr=r/63*255,cg=g/63*255,cb=b/63*255;let bd=1e18,bi=0;
    for(let i=0;i<PV.length;i++){const dr=(cr-PV[i][0])*.9,dg=(cg-PV[i][1])*1.2,db=(cb-PV[i][2])*.8,d=dr*dr+dg*dg+db*db;if(d<bd){bd=d;bi=i}}
    const o=(((b>>3)*64+g)*512+(b&7)*64+r)*4;lut.set(PV[bi],o);lut[o+3]=255}
  tex(4,gl.NEAREST,gl.CLAMP_TO_EDGE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,512,512,0,gl.RGBA,gl.UNSIGNED_BYTE,lut)}
```

In Godot, bake this LUT once to a PNG in the repo or build it at load into an `ImageTexture`.

**The texture itself** (`proto/water/water.png`): Hamza's 1254 px painting downsampled to 256 px by taking, per 5x5 block, the brightest pixel if its luminance > 110 (keeps the gold glints) and the block average otherwise, then made seamless by blending with a half-shifted copy. Use the PNG as is; don't regenerate it.

## 8. Lights

Per light: `[screen x, waterline y, width, length, colour (0-1), strength]`. Max 16.

```js
function lights(ox,oy){const L=[],fb=ROOF.y+ROOF.h+FACE+oy;
  L.push([moonX(),HOR+oy,2,300,[.95,.93,1],.8]);
  L.push([300+ox,fb,3,80,[1,.3,.85],1.1]);
  L.push([163+ox,fb,2,50,[.3,.95,1],.9]);L.push([398+ox,fb,2,50,[1,.35,.85],.9]);
  for(const [,x,y] of SUNKP)L.push([x+ox,y+oy+1,1.5,16,[1,.75,.45],.35]);
  for(let i=0;i<WINS.length&&L.length<16;i+=Math.max(1,Math.ceil(WINS.length/10))){const [x,c]=WINS[i];L.push([ROOF.x+x+ox,fb,1.2,18,c==='#ffc861'?[1,.78,.38]:[1,.55,.82],.5])}
  return L}
```

- Moon: from the moon's x at the horizon, width 2, length 300, white-violet, .8.
- Neon sign: width 3, length 80, pink (1,.3,.85), 1.1. Lamp pylons: width 2, length 50, cyan (.3,.95,1) and pink, .9.
- Lit windows in the bottom row of each wall: width 1.2, length 18, warm (1,.78,.38) or pink (1,.55,.82), .5 (every Nth window so the total stays <= 16).
- Sunk props: width 1.5, length 16, (1,.75,.45), .35.
- Scene test extras: torches/braziers (1,.6,.25) width 1.6-2; burning bridges add a flickering light (width = bridge width x .25, length 40, strength 1.3 x (.85 + .15 sin 13t)); an exploding barrel adds (6, 60, 1.5) while it burns.
- In the game, any light source in the level (lamps, neon, fire effects, lava, Lamplighter abilities) should register a light like this.

## 9. Rain (live, at game-pixel size)

Never a stretched full-screen rain sheet (it looked blurry and chunky). 130 drops (Rain) or 260 (Storm), 60% near / 40% far. A drop falls from 200-340 px above its landing spot, near at 420-510 px/s (6-8 px streak, alpha .6, #cfc8ff), far at 280 px/s (3 px, alpha .28, #8a7ab8), slanting .22 (.38 in a storm) px sideways per px down. Near drops that land on water poke the sim and leave a 2-pixel splash for .18 s. Drawn as two batched paths (one per depth), not one rect call per pixel.

```js
function newDrop(any){const near=rnd()<.6,x=cam.x+(rnd()-.55)*(VW+60),ty=cam.y+(rnd()-.5)*VH*1.05,fall=200+rnd()*140;return{near,x,ty,y:any?ty-rnd()*fall:ty-fall,v:near?420+rnd()*90:280,len:near?6+(rnd()*3|0):3}}
function rainStep(dt){const want=S.storm?260:S.rain?130:0;while(drops.length<want)drops.push(newDrop(true));if(drops.length>want)drops.length=want;
  const sl=S.storm?.38:.22;for(const d of drops){d.y+=d.v*dt;d.x+=d.v*sl*dt;if(d.y>=d.ty){if(d.near&&d.ty>HOR+2&&!inRoof(d.x,d.ty)){poke(d.x,d.ty,.7,2);hits.push({x:d.x,y:d.ty,t:0})}Object.assign(d,newDrop(false))}}
  for(const h of hits)h.t+=dt;hits=hits.filter(h=>h.t<.18)}
function rainDraw(ox,oy){const sl=S.storm?.38:.22;
  for(const near of [false,true]){tg.beginPath();for(const d of drops){if(d.near!==near)continue;const x=d.x+ox,y=d.y+oy;if(y<-10||y>VH+10||x<-10||x>VW+10)continue;
    for(let i=0;i<d.len;i++)tg.rect(Math.round(x-i*sl)*Q,Math.round(y-i)*Q,Q,Q)}tg.globalAlpha=near?.6:.28;tg.fillStyle=near?'#cfc8ff':'#8a7ab8';tg.fill()}
  tg.globalAlpha=.8;tg.fillStyle='#e8e4ff';for(const h of hits){const x=Math.round(h.x+ox)*Q,y=Math.round(h.y+oy)*Q,u=h.t<.09?1:2;tg.fillRect(x-u*Q,y-u*Q,Q,Q);tg.fillRect(x+u*Q,y-u*Q,Q,Q)}tg.globalAlpha=1}
```

## 10. Weather, lightning, sound

- Storm: a lightning flash every 5-13 s (`flash = 1`, then .7 again 140 ms later, decaying 2.2 per s); the flash brightens the water (shader) and lights multiply by 1 + 1.5 x flash; a violet `lighter` wash on the top layer at flash x .22. Thunder = the game's title thunder (low-passed noise sweeping 2400 to 70 Hz over 3.5 s + a 48 to 28 Hz sine).
- Sound (Web Audio, starts on first tap): the game's title rain (two filtered noise layers) faded by Rain/Storm, wind (low-passed noise with a .07 Hz sweep, louder in a storm), water lapping (low-passed noise swept at .45 Hz, louder when rougher), splash = falling sine plunk + band-passed noise.
- Fog: section 3, layer 3.

## 11. PixelFX effects on the water

Rendered from https://github.com/patch-gg/pixelfx in the water's own palette (`tools/pfx/setW.json`, palette `#0f102a #17142f #271c41 #4b2d4a #704061 #9a5a78 #d2865a #ffe3b0`), `--no-actor`, into `proto/water/fx/` with its own manifest: `splash` (tap, scale .8), `geyser` (.6), `wave` (wave-crash, .4-.55, random flip), `whirl` (whirlpool loop, .7-.8, alpha .8), `jet` (water-jet loop off a wall, .55), `ripples`, `drops` (rain-splash), `drip`, `bubbles` (the last two are side views; unused). Sprites are drawn at whole game pixels on the Q layer. The environment set (`proto/scene/fx/`, `tools/pfx/setE.json`) is listed with its rules in `docs/PORT_KICKOFF.md`.

## 12. Performance rules (learned on real phones, 1-2 Dec)

- **60 fps cap with slack**: draw when `now - lastDraw >= 1000/60 - 4` ms. A tight cap (16.4 ms) dropped 120 Hz phones (iPhone 17 Pro Max, S23 Ultra) to 40 fps by skipping to every third refresh. In Godot just use the engine's frame cap, but keep this in mind for any manual throttling.
- Water at game resolution only. One water pass. Redraw/upload REFL, UNDER and the still scene only when the camera or a roof object changes. Upload the height field only when it stepped.
- Palette via LUT; lights culled outside their streak; arithmetic hash (no `sin` hash) for noise.
- **Do not add**: god rays (ported once, too costly even on an iPhone 17 Pro Max; in git at 1dd89ff), full-screen weather sheets.
- Auto quality: below 50 fps for two 2 s windows, drop the Q layers to 1 canvas px per game px.

## 13. Checklist to call it "the same"

- Side by side with the live web test at the same camera spot: same palette (no colours outside the 20), same dither pattern, ripples bounce off walls, moon streak from the horizon, pink/cyan streaks under the sign and lamps that break up into glints, reflections of the skyline and wall wobble, sunk roof visible with moving caustics, foam band along walls, rain rings where drops land, lightning lifts the whole surface.
- 60 fps on Hamza's iPhone with Rain + Storm + Fog on.
