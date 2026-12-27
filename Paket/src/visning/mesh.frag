in vec3 N,C,point;
in vec4 T;
in vec2 tex;
in float ao;
uniform sampler2D bump,rm;
uniform float wire;
#ifdef GL_ES
uniform highp sampler2DShadow direct;
#else
uniform sampler2DShadow direct;
#endif
uniform vec2 angle;
out vec4 outColor;
float sat(float v){return clamp(v,0.,1.);}
vec3 srgb(vec3 x){return mix(x*12.92,1.055*pow(max(x,vec3(0.)),vec3(1./2.4))-.055,step(vec3(.0031308),x));}
void main(){
 vec3 n=normalize(N),t=normalize(T.xyz-n*dot(n,T.xyz));
 vec3 norm=texture(bump,tex).xyz*2.-1.;
 n=normalize(mat3(t,cross(n,t)*T.w,n)*norm)*(gl_FrontFacing?1.:-1.);
 vec3 prop=texture(rm,tex).rgb;
 float rough=clamp(prop.g,.09,1.),metal=prop.b;
 float b=clamp(angle.y,-.32,1.0);
 vec3 up=vec3(0.,cos(b),sin(b)),toward=vec3(0.,-sin(b),cos(b));
 vec3 V=vec3(0.,0.,1.),L=normalize(vec3(-.65,0.,0.)+up+toward*.55),H=normalize(V+L),R=reflect(-V,n);
 float key=max(0.,dot(n,L));
 float visibility=0.;
 vec3 at=point;at.z-=.00048+.00086*(1.-key);
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
  visibility+=texture(direct,at+vec3(vec2(float(i),float(j))*.000434,0.))/9.;
 }
 visibility=mix(1.,.16+.84*visibility,smoothstep(-.17,.085,angle.y));
 key*=visibility;
 float top=sat(dot(n,up)*.5+.5);
 float ndv=sat(n.z),f=pow(1.-ndv,4.);
 vec3 f0=mix(vec3(.038),C,metal);
 vec3 amb=mix(vec3(.43,.39,.33),vec3(.55,.685,.87),top);
 vec3 fill=vec3(.84,.9,1.)*.22*sat(dot(n,normalize(vec3(1.,.32,.42))));
 vec3 diff=C*(1.-metal)*(amb+vec3(1.27,1.11,.88)*key+fill);
 float gloss=pow(sat(dot(n,H)),mix(310.,8.,rough*rough));
 float ry=dot(R,up);
 vec3 env=mix(vec3(.39,.335,.265),vec3(.15,.23,.245),smoothstep(-.47,-.02,ry));
 env=mix(env,vec3(.96,1.09,1.22),smoothstep(-.07,.04+rough*.36,ry));
 env=mix(env,vec3(.25,.51,.91),smoothstep(.08,.85,ry));
 vec3 reflection=(env*(1.-.86*rough)+gloss*visibility*vec3(4.,3.7,3.3))*(f0+(1.-f0)*f*.43);
 vec3 lit=max(vec3(.0),(diff+reflection)*(.28+.72*pow(ao,1.38)));
 lit=mix(lit,vec3(.015,.18,.285),wire);
 vec3 v=lit*1.01;
 vec3 highlight=max(v-.71,vec3(0.));
 v=min(v,vec3(.71))+.29*(1.-exp(-highlight/.38));
 outColor=vec4(srgb(v),1.);
}
