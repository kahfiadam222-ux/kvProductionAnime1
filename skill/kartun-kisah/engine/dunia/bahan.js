// Bahan PBR tunggal untuk semua benda dunia: pola permukaan prosedural, matahari dengan bayangan lembut (PCSS), cahaya langit, kabut udara.
export const BISING = /* glsl */`
float ak(vec3 p){ p = fract(p*vec3(.1031,.1030,.0973)); p += dot(p,p.yxz+33.33); return fract((p.x+p.y)*p.z); }
float n3(vec3 p){ vec3 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(mix(ak(i),ak(i+vec3(1,0,0)),f.x),mix(ak(i+vec3(0,1,0)),ak(i+vec3(1,1,0)),f.x),f.y),mix(mix(ak(i+vec3(0,0,1)),ak(i+vec3(1,0,1)),f.x),mix(ak(i+vec3(0,1,1)),ak(i+vec3(1,1,1)),f.x),f.y),f.z); }
float f3(vec3 p){ return (n3(p)*.5+n3(p*2.03+7.1)*.25+n3(p*4.1+3.7)*.125+n3(p*8.3+1.9)*.0625)/.9375; }
vec3 vor(vec2 p){ vec2 i=floor(p), f=fract(p); float a=9.,b=9.,d=0.; for(int y=-1;y<2;y++) for(int x=-1;x<2;x++){ vec2 g=vec2(x,y); vec2 o=vec2(ak(vec3(i+g,1.)),ak(vec3(i+g,7.))); float e=length(g+o-f); if(e<a){ b=a; a=e; d=ak(vec3(i+g,13.)); } else if(e<b) b=e; } return vec3(a,b,d); }
`;
/** Warna langit menurut arah pandang; rumus yang sama dipakai JS (cahaya langit) dan shader waktu putar. */
export const LANGIT = /* glsl */`
uniform vec3 lgAtas, lgTengah, lgBawah, lgTanah, lgSilau; uniform vec3 arahM; uniform vec2 lgAtur; // x: ketinggian peralihan, y: sebaran silau
vec3 langit(vec3 d){ float h=d.y; vec3 c = mix(lgBawah, lgTengah, smoothstep(0.,lgAtur.x,h)); c = mix(c, lgAtas, smoothstep(lgAtur.x*.6, .95, h)); float s=max(dot(d,arahM),0.); vec2 a=normalize(d.xz+1e-4), b=normalize(arahM.xz+1e-4); float sm=max(dot(a,b),0.); c += lgSilau*(pow(s,lgAtur.y)*.55 + pow(s,lgAtur.y*12.)*.8 + pow(sm,6.)*exp(-max(h,0.)*5.)*.38); return h<0. ? mix(c, lgTanah, smoothstep(0.,-.12,h)) : c; }
`;
const KEPALA = '#version 300 es\nprecision highp float; precision highp int; precision highp sampler2D; precision highp sampler2DShadow;\n';
const VS = /* glsl */`
layout(location=0) in vec3 position; layout(location=1) in vec3 normal; layout(location=2) in vec3 warna; layout(location=3) in vec4 sifat; layout(location=4) in float pola; layout(location=5) in vec2 uv;
#ifdef INST
layout(location=6) in vec4 i0; layout(location=7) in vec4 i1; layout(location=8) in vec4 i2; layout(location=9) in vec4 iw;
#endif
uniform mat4 mV, mP; uniform float waktuV;
out vec3 vP, vN, vW; out vec4 vS; flat out int vK; out vec2 vU; flat out float vA; out float vJ;
void main(){ vec3 q=position, n=normal; vW=warna; vA=0.;
#ifdef INST
  vec4 h=vec4(q,1.); q=vec3(dot(i0,h),dot(i1,h),dot(i2,h)); vec3 c0=vec3(i0.x,i1.x,i2.x), c1=vec3(i0.y,i1.y,i2.y), c2=vec3(i0.z,i1.z,i2.z); n=c0*n.x/dot(c0,c0)+c1*n.y/dot(c1,c1)+c2*n.z/dot(c2,c2); vW*=iw.rgb; vA=iw.a;
#endif
  vP=q; vN=normalize(n); vS=sifat; vK=int(pola+.5); vU=uv; vec4 w=mV*vec4(q,1.); vJ=-w.z; gl_Position=mP*w; }`;
const FS = BISING + LANGIT + /* glsl */`
layout(location=0) out vec4 o0; layout(location=1) out vec4 o1; layout(location=2) out vec4 o2; layout(location=3) out vec4 o3;
in vec3 vP, vN, vW; in vec4 vS; flat in int vK; in vec2 vU; flat in float vA; in float vJ;
uniform sampler2D tBy0, tBy1, tPantul; uniform sampler2DShadow tBs0, tBs1; uniform mat4 mBy0, mBy1; uniform vec4 parBy0, parBy1; uniform vec3 cameraPosition; uniform vec3 pantul; uniform vec2 petakP; // bayangan: 1/ukuran, lebar meter, kedalaman meter, tan(besar matahari); pantul: 1/lebar, 1/tinggi, ada
uniform vec3 matahari; uniform vec3 sh[9]; uniform vec4 tutup; uniform vec3 kabut; uniform vec4 parK; uniform vec4 lampu[10], lampuW[10]; uniform int nLampu; uniform float waktu, segara;
#define PI 3.14159265
float pudar(float sel, vec2 u){ vec2 w=fwidth(u); return smoothstep(.55*sel, .16*sel, max(w.x,w.y)); }
/** Pola permukaan: mengubah warna, kasar, logam, nyala; h = tinggi timbul (meter); tl = tembus cahaya. */
void rinci(int k, vec2 u, vec3 P, vec3 N, inout vec3 a, inout float r, inout float m, inout float e, inout float h, inout float tl){
  float b1=f3(P*.9+vA*31.), b2=n3(P*7.3+vA*17.);
  if (k==0) { a*=.86+.28*b1; h=b2*.004; }
  else if (k==1) { float w=f3(P*vec3(.42,.42,.42)+3.)*2.2, s=f3(P*vec3(.30,2.1,.30)+w), c=n3(P*1.9+w), rt=smoothstep(.030,.0,abs(c-.5))*smoothstep(.46,.60,f3(P*.7+40.)), hl=f3(P*4.7); a*=(.50+.95*s)*(.80+.42*hl)*(1.-.45*rt); a=mix(a, a*vec3(1.12,1.,.86), smoothstep(.45,.7,b1)); h=s*.22+hl*.09-rt*.05; r=.92; }
  else if (k==2) { float q=pudar(.08,u); vec2 b=vec2(u.x/.25, u.y/.085); float br=floor(b.y); b.x+=.5*mod(br,2.); vec2 id=floor(b), f=fract(b); float g=smoothstep(0.,.07,f.x)*smoothstep(1.,.93,f.x)*smoothstep(0.,.16,f.y)*smoothstep(1.,.84,f.y), t=ak(vec3(id,3.)); vec3 bt=a*(.58+.74*t)*(.82+.36*b2); vec3 mr=mix(a*.42,vec3(.30,.26,.23),.35); a=mix(a*(.72+.5*b1), mix(mr,bt,g), q); float kt=f3(P*vec3(1.6,.35,1.6)); a*=mix(.62,1.12,smoothstep(.28,.62,kt)); h=g*.014*q+b2*.005; r=.9; }
  else if (k==3) { float q=pudar(.34,u); vec2 b=vec2(u.x/.78, u.y/.38); float br=floor(b.y); b.x+=.5*mod(br,2.)+.13*ak(vec3(br,1.,2.)); vec2 id=floor(b), f=fract(b), t=min(f,1.-f)*vec2(.78,.38); float au=(f3(P*6.)-.5)*.035, g=smoothstep(.004,.030,min(t.x,t.y)+au), z=ak(vec3(id,5.)); a*=mix(1.,(.70+.5*z)*mix(.30,1.,g),q)*(.72+.52*b1)*(.88+.24*b2); float kt=f3(P*vec3(1.9,.28,1.9)+9.); a*=mix(.60,1.08,smoothstep(.26,.60,kt)); h=(g*.022+z*.006)*q+f3(P*5.)*.02; r=.9; }
  else if (k==4) { float w=.19, q=pudar(w,u); float id=floor(u.x/w), f=fract(u.x/w), t=ak(vec3(id,2.,1.)), sr=n3(vec3(u.x*46.,u.y*1.7+t*50.,t*9.)), sb=n3(vec3(id*7.,u.y*.55+t*9.,3.)); float g=smoothstep(0.,.07,f)*smoothstep(1.,.93,f); a*=mix(1.,(.62+.6*t)*mix(.28,1.,g),q)*(.70+.48*sr)*(.80+.38*sb); h=(g*.010)*q+sr*.003; r=.78; }
  else if (k==5) { float w=n3(vec3(P.x*1.3,P.y*.8,P.z*1.3))*2., al=abs(n3(vec3(u.x*7.+w,u.y*1.05,1.)) -.5)*2., hl=n3(vec3(u.x*26.,u.y*4.,4.)); a*=(.34+.95*al)*(.76+.42*hl)*(.8+.4*b1); h=al*.05+hl*.012; r=.95; }
  else if (k==6) { a*=.66+.66*b1; a*=.86+.3*b2; r=.55; tl=max(tl,.75); }
  else if (k==7) { vec2 w=vec2(.17,.20); float q=pudar(w.x,u); vec2 b=u/w; float br=floor(b.y); b.x+=.5*mod(br,2.); vec2 id=floor(b), f=fract(b); float t=ak(vec3(id,9.)), l=1.-abs(f.x-.5)*2.; float g=smoothstep(.0,.22,f.y)*smoothstep(0.,.18,l); a*=mix(1.,(.60+.64*t)*mix(.25,1.,g),q)*(.72+.5*b1); h=(l*.022+(1.-f.y)*.022)*q; r=.72; }
  else if (k==8) { float s=f3(P*1.1)*3.4, v=pow(1.-abs(sin((P.x*.8+P.y*.55+P.z*.4+s)*1.7)),9.), v2=pow(1.-abs(sin((P.x*-.5+P.y*1.1+s*1.7)*2.9)),16.); a*=(.90+.16*b1); a=mix(a,a*vec3(.62,.58,.56),v*.75); a=mix(a,a*vec3(.90,.74,.46),v2*.55); r=mix(.24,.42,b1); h=0.; }
  else if (k==9) { vec3 v=vor(u*1.3+f3(P)*1.2); float rt=smoothstep(.05,.0,v.y-v.x), s=f3(P*vec3(.8,1.7,.8)); a=mix(a*vec3(.36,.62,.86),a*1.12,smoothstep(.25,.78,s)); a=mix(a,vec3(.92,.98,1.),rt*.55); r=mix(.07,.30,b2); tl=max(tl,.55); h=s*.10+rt*.02; }
  else if (k==10) { vec2 w=vec2(1.1,.74); float q=pudar(.3,u); vec2 b=u/w; float br=floor(b.y); b.x+=.5*mod(br,2.); vec2 id=floor(b), f=fract(b), d=min(f,1.-f)*w; float g=smoothstep(.0,.022,min(d.x,d.y)), t=ak(vec3(id,4.)); vec2 pk=abs(fract(b*vec2(5.,4.))-.5)/vec2(5.,4.)*w; float pr=smoothstep(.035,.022,length(pk))*step(min(d.x,d.y),.10)*q; float kt=smoothstep(.50,.72,f3(P*vec3(1.4,.5,1.4))+.18*(1.-g)); a*=mix(1.,(.72+.5*t)*mix(.35,1.,g),q)*(.84+.3*b2); vec3 krt=vec3(.33,.13,.055)*(.6+.8*b2); a=mix(a,krt,kt*.85); r=mix(mix(.30,.52,b2),.95,kt); m=mix(m,.05,kt); h=(g*.012+pr*.016)*q; }
  else if (k==11) { float q=pudar(.012,u), t=sin(u.x*520.)*sin(u.y*520.); a*=(.80+.32*b1)*(1.+.10*t*q); float kt=f3(P*vec3(2.2,.6,2.2)); a*=mix(.72,1.06,smoothstep(.3,.6,kt)); r=.92; tl=max(tl,.42); h=b1*.02; }
  else if (k==12) { float w=f3(vec3(P.xz*.35,1.))*7., rp=sin((P.x*.6+P.z)*9.+w), bt=smoothstep(.80,.92,n3(P*9.)); a*=(.86+.20*b1)*(.96+.07*rp); a*=1.-.35*bt; h=rp*.010*smoothstep(.3,.7,b1)+bt*.012; r=.97; }
  else if (k==13) { vec3 v=vor(P.xz*7.5); float bt=smoothstep(.36,.20,v.x+.1*b2)*step(.90,v.z), s=f3(P*2.6); a*=(.58+.80*s)*(.85+.3*b2); a=mix(a,a*mix(.62,1.22,fract(v.z*37.)),bt*.7); h=s*.05+bt*.012; r=.96; }
  else if (k==14) { vec2 uv2=abs(N.y)>.6?P.xz:vec2(P.x+P.z,P.y); vec3 v=vor(uv2*.95+f3(P*.8)*1.7), v2=vor(uv2*2.7+4.); float c=smoothstep(.13,.0,v.y-v.x), c2=smoothstep(.07,.0,v2.y-v2.x)*.55*smoothstep(.45,.7,b1), g=max(c,c2)*smoothstep(.22,.60,f3(P*.55+20.)); a*=(.55+.7*f3(P*5.)); a=mix(a,vec3(1.,.30,.045),g); a=mix(a,vec3(1.,.72,.22),smoothstep(.55,1.,g)); e=max(e,g*(1.4+2.0*g)); h=f3(P*3.)*.12-g*.07; r=.88; }
  else if (k==16) { float s=f3(P*1.4), t=n3(P*vec3(23.,5.,23.)); a*=(.52+.86*s)*(.72+.52*t); a=mix(a,a*vec3(1.35,1.12,.62),smoothstep(.56,.76,f3(P*.7+9.))*.6); h=t*.03+s*.05; r=.95; tl=.25; }
  else if (k==17) { r=.05; m=.92; float s=n3(P*2.+vA*9.); a*=.90+.2*s; h=0.; }
  else if (k==18) { float s=n3(vec3(u.x*58.,u.y*2.2,vA*5.)), t=n3(vec3(u.x*13.,u.y*1.1,7.)); a*=(.44+.80*s)*(.74+.5*t); h=s*.02; r=.96; }
  else if (k==19) { float q=pudar(.10,u); vec2 b=u/.34, f=abs(fract(b)-.5); float d=min(length((f-vec2(.25,.25))*vec2(1.,1.)*mat2(.707,-.707,.707,.707)*vec2(1.7,1.)),1.), c=smoothstep(.20,.16,d)-smoothstep(.115,.085,d), t=smoothstep(.055,.035,length(f-.5))+smoothstep(.045,.03,length(f)), j=max(c,t); vec3 em=vec3(.56,.36,.12); a=mix(a*(.8+.3*b1), em, clamp(j,0.,1.)*.85*q); r=.82; tl=max(tl,.34); }
  else if (k==20) { float s=f3(P*.8), g=pow(n3(P*46.),18.); a*=.90+.12*s; a=mix(a*vec3(.80,.90,1.04),a,smoothstep(.2,.6,s)); a+=g*.9; r=.72; h=f3(P*2.2)*.09; tl=.35; }
  else if (k==21) { float q=pudar(.5,u); vec2 b=u/vec2(1.05,1.35), id=floor(b), f=fract(b); float w=step(abs(f.x-.5),.21)*step(abs(f.y-.46),.29), z=ak(vec3(id,vA*7.+3.)), n=step(.44,z); a*=(.70+.5*b1)*(.9+.2*b2); a=mix(a,mix(vec3(.03,.035,.05),vec3(1.,.56,.20),n),w*q); e=max(e,w*n*(1.0+1.6*z)*mix(.45,1.,q)); h=-w*.05*q; r=.88; }
  else if (k==25) { vec2 w=vec2(1.15); float q=pudar(.4,u); vec2 b=u/w, id=floor(b), f=fract(b), d=min(f,1.-f)*w; float g=smoothstep(.004,.016,min(d.x,d.y)), t=ak(vec3(id,6.)), s=f3(P*1.1+t*9.)*3.4, v=pow(1.-abs(sin((P.x*.8+P.z*.6+s)*1.7)),10.); a*=(.86+.20*t)*(.92+.14*b1); a=mix(a,a*vec3(.66,.62,.60),v*.55); a*=mix(1.,mix(.42,1.,g),q); r=mix(.16,.46,b1)+(1.-g)*.3; h=g*.006*q; }
  else if (k==22) { vec3 v=vor(P.xz*.62+n3(P*.7)*.4); float g=smoothstep(.10,.0,v.y-v.x), s=f3(P*2.2); a*=.92+.12*s; a=mix(a*vec3(.92,.96,1.02),vec3(1.),g*.8); h=g*.045+s*.008; r=mix(.10,.80,max(g,smoothstep(.45,.72,s))); }
  else if (k==23) { float w=f3(P*vec3(.22,.3,.22))*3.2, y=P.y*1.55+w+n3(P*vec3(.8,.4,.8))*.7, g=fract(y), t=ak(vec3(floor(y),1.,1.)), hl=n3(vec3(P.x*2.,P.y*34.+w*20.,P.z*2.)); vec3 k1=a, k2=a*vec3(1.42,1.36,1.30), k3=a*vec3(.62,.46,.48); a=mix(mix(k1,k2,smoothstep(.2,.8,t)),k3,step(.78,t)); a*=(.84+.30*hl)*(.86+.24*smoothstep(0.,.35,g)); h=smoothstep(0.,.3,g)*.05+hl*.014; r=.94; }
}
float bayangK(sampler2D tb, sampler2DShadow ts, mat4 M, vec4 par, vec3 P, vec3 N, float acakP, out bool dalam){ vec4 q=M*vec4(P+N*.8*par.x*par.y,1.); vec3 s=q.xyz*.5+.5; dalam=!(s.x<.01||s.x>.99||s.y<.01||s.y>.99||s.z>1.); if(!dalam) return 1.; float R=par.w*par.z/par.y, bl=0., nb=0., bs=.6*par.x*par.y/par.z; for(int i=0;i<12;i++){ float a=(float(i)+acakP)*2.39996, r=sqrt((float(i)+.5)/12.)*max(R*.10,par.x*2.); float d=texture(tb,s.xy+vec2(cos(a),sin(a))*r).r; if(d<s.z-bs*2.){ bl+=d; nb+=1.; } } if(nb<.5) return 1.; float w=clamp((s.z-bl/nb)*R, par.x*.9, .045), k=0.; for(int i=0;i<18;i++){ float a=(float(i)+acakP)*2.39996, r=sqrt((float(i)+.5)/18.)*w; k+=texture(ts,vec3(s.xy+vec2(cos(a),sin(a))*r,s.z-bs-w*.012)); } return k/18.; }
float bayang(vec3 P, vec3 N, float a){ bool d; float k=bayangK(tBy0,tBs0,mBy0,parBy0,P,N,a,d); if(d) return k; return bayangK(tBy1,tBs1,mBy1,parBy1,P,N,a,d); }
vec3 iradiasi(vec3 n){ return max(sh[0]+sh[1]*n.y+sh[2]*n.z+sh[3]*n.x+sh[4]*n.x*n.y+sh[5]*n.y*n.z+sh[6]*(3.*n.z*n.z-1.)+sh[7]*n.x*n.z+sh[8]*(n.x*n.x-n.y*n.y), vec3(0.)); }
vec3 ggx(vec3 N, vec3 V, vec3 L, float r, vec3 F0){ vec3 H=normalize(V+L); float a=max(r*r,.003), a2=a*a, nh=max(dot(N,H),0.), nl=max(dot(N,L),0.), nv=max(dot(N,V),.02), vh=max(dot(V,H),0.), d=nh*nh*(a2-1.)+1.; float D=a2/(PI*d*d), k=(r+1.)*(r+1.)/8., G=1./((nl*(1.-k)+k)*(nv*(1.-k)+k)*4.); return (F0+(1.-F0)*pow(1.-vh,5.))*D*G*nl; }
void main(){ float jr=vJ; vec3 V=normalize(cameraPosition-vP), N=normalize(vN); bool dua=vS.w>0.||vK==6||vK==11||vK==19; if(dot(N,V)<0.&&dua) N=-N;
  vec3 a=vW; float r=vS.x, m=vS.y, e=vS.z, h=0., tl=0., ga=0.; vec2 alir=vec2(0.); float ac=ak(vec3(gl_FragCoord.xy,3.)); vec3 lit=vec3(0.), amb=vec3(0.); float tepiAir=0.;
  if (vK==15||vK==24) { // air: riak, pantulan langit, warna dalam menurut warna titiknya
    bool tj=vK==24; if (tj) { float g=n3(vec3(vU.x*5.,vU.y*.55,1.))*.6+n3(vec3(vU.x*17.,vU.y*1.6,5.))*.4, b=smoothstep(.40,.74,g); a=mix(a,vec3(.90,.97,1.),b*.85); r=.35; alir=vec2(0.,-1.); ga=1.; }
    else { float w1=f3(vec3(vP.xz*.55,1.)), d=length(vP-cameraPosition), sc=clamp(18./d,.05,1.); vec2 g=vec2(n3(vec3(vP.xz*vec2(1.5,3.1),2.))-.5, n3(vec3(vP.xz*vec2(2.3,4.4),9.))-.5)+.5*vec2(n3(vec3(vP.xz*vec2(5.,9.),4.))-.5,n3(vec3(vP.xz*vec2(6.,11.),7.))-.5); N=normalize(vec3(g.x*.30*sc*(1.+segara),1.,g.y*.30*sc*(1.+segara))); a*=.72+.55*w1; r=.05; ga=1.; tepiAir=1.; alir=vS.yy*vec2(1.,0.); m=0.; } }
  else { rinci(vK,vU,vP,N,a,r,m,e,h,tl); if (h!=0.) { vec3 sx=dFdx(vP), sy=dFdy(vP), r1=cross(sy,N), r2=cross(N,sx); float dt=dot(sx,r1); vec3 g=sign(dt)*(dFdx(h)*r1+dFdy(h)*r2); vec3 M=normalize(abs(dt)*N-g); if (dot(M,V)>-.2) N=normalize(mix(N,M,.9)); }
    if (tutup.a>0. && vS.w<=0. && vS.z<=0. && vS.x>.6 && (vK<=5||vK==7||vK==10||vK==14||vK==18||vK==21||vK==23||vK==9)) { float q=smoothstep(.98-tutup.a*.85, 1.16-tutup.a*.85, N.y*.62+f3(vP*1.3+5.)*.72+(tutup.a-.5)*.2); vec3 t=tutup.rgb*(.72+.55*f3(vP*3.7)); a=mix(a,t,q); r=mix(r,.92,q); m*=1.-q; e*=1.-q*.8; } }
  a=clamp(a,vec3(.002),vec3(1.)); vec3 F0=mix(vec3(tepiAir>0.?.022:.042),a,m), df=a*(1.-m); float by=bayang(vP,N,ac*6.), nl=dot(N,arahM); vec3 R=reflect(-V,N);
  lit += df/PI*matahari*max(nl,0.)*by*PI*.32 + ggx(N,V,arahM,max(r,.06),F0)*matahari*by*.32; if (tl>0.) lit += df*matahari*.32*tl*(max(-nl,0.)*.55+pow(max(dot(-V,arahM),0.),5.)*.9)*mix(.35,1.,by);
  for (int i=0;i<nLampu;i++) { vec3 d=lampu[i].xyz-vP; float l=length(d), at=pow(max(1.-l/lampu[i].w,0.),2.)/(1.+l*l*.35); if (at>0.) { d/=l; lit+=(df*max(dot(N,d)*.8+.2,0.)+ggx(N,V,d,max(r,.18),F0)*.6)*lampuW[i].rgb*lampuW[i].a*at; } }
  float fr=pow(1.-max(dot(N,V),0.),5.); vec3 Fs=F0+(max(vec3(1.-r),F0)-F0)*fr, sk=mix(langit(vec3(R.x,abs(R.y),R.z)), iradiasi(R), r*r*.9); if (pantul.z>.5&&(tepiAir>0.||(vK==22&&r<.35))) { vec4 pt=texture(tPantul, petakP+gl_FragCoord.xy*pantul.xy+vec2(N.x,N.z)*vec2(.05,.12)*(tepiAir>0.?1.:.12)); sk=mix(sk,pt.rgb,pt.a); } if(m>.3&&vK!=17) sk=mix(sk,vec3(dot(sk,vec3(.3,.5,.2)))*vec3(1.12,1.0,.84),.78*m); amb += df*iradiasi(N) + sk*Fs*(1.-r*.55);
  if (tl>0.) amb += df*iradiasi(-N)*tl*.45;
  lit += a*e; // kabut udara
  float jauh=length(vP-cameraPosition), tb=exp(-max(vP.y,0.)*parK.y), f=1.-exp(-pow(jauh*parK.x,1.25)*mix(.35,1.,tb)); f=min(f*parK.z,.985); vec3 K=mix(kabut,lgSilau*.9+kabut*.5,pow(max(dot(-V,arahM),0.),5.)*parK.w); lit=lit*(1.-f)+K*f; amb*=1.-f;
  o0=vec4(min(lit,vec3(60.)),1.); o1=vec4(amb,jr); o2=vec4(N*.5+.5,sqrt(dot(a,vec3(.2126,.7152,.0722)))*(1.-f)); o3=vec4(clamp(vS.w,0.,1.),alir*.5+.5,ga); }`;
const FS_BY = `layout(location=0) out vec4 o0; void main(){ o0=vec4(gl_FragCoord.z,0.,0.,1.); }`;
const FS_PRA = `in float vJ; in vec3 vP; uniform vec3 batas; void main(){ if(vJ<batas.x||vJ>batas.y||vP.y<batas.z) discard; }`;
const FS_G = `layout(location=0) out vec4 o0; in vec3 vP, vN; in float vJ; uniform vec3 cameraPosition; uniform mat4 mV; void main(){ vec3 n=normalize(vN); if(dot(n,cameraPosition-vP)<0.) n=-n; o0=vec4(mat3(mV)*n,vJ); }`;
export const SUMBER = { benda: [VS, FS], bayang: [VS, FS_BY], pra: [VS, FS_PRA], g: [VS, FS_G] };
export { KEPALA };
