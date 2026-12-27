layout(location=0) in vec3 position;
layout(location=1) in vec3 normal;
layout(location=2) in vec2 uv;
layout(location=3) in vec4 tangent;
layout(location=4) in vec3 albedo;
layout(location=5) in float occlusion;
uniform vec3 center,fit;
uniform vec2 angle,offset;
out vec3 N,C,point;
out vec4 T;
out vec2 tex;
out float ao;
vec3 sunPoint(vec3 d,float a,float k){
 vec3 p=vec3(cos(a)*d.x-sin(a)*d.z,d.y,sin(a)*d.x+cos(a)*d.z);
 vec3 light=normalize(vec3(-.65,1.,.55));
 vec3 axis=normalize(cross(vec3(0.,1.,0.),light));
 return vec3(dot(p,axis),dot(p,cross(light,axis)),-dot(p,light))*k;
}
void main(){
 float a=angle.x,b=angle.y;
 vec3 side=vec3(cos(a),0.,-sin(a)),eye=vec3(sin(a)*cos(b),sin(b),cos(a)*cos(b)),up=cross(eye,side);
 mat3 R=transpose(mat3(side,up,eye));
 vec3 p=R*(position-center);
 vec3 v=p*fit;
 gl_Position=vec4(v.xy+offset,-v.z,1.);
 N=R*normal;C=albedo;tex=uv;T=vec4(R*tangent.xyz,tangent.w);ao=occlusion;point=sunPoint(position-center,a,fit.z)*.5+.5;
}
