layout(location=0) in vec3 position;
uniform vec3 center;
uniform float angle,scale;
vec3 sunPoint(vec3 d,float a,float k){
 vec3 p=vec3(cos(a)*d.x-sin(a)*d.z,d.y,sin(a)*d.x+cos(a)*d.z);
 vec3 light=normalize(vec3(-.65,1.,.55));
 vec3 axis=normalize(cross(vec3(0.,1.,0.),light));
 return vec3(dot(p,axis),dot(p,cross(light,axis)),-dot(p,light))*k;
}
void main(){gl_Position=vec4(sunPoint(position-center,angle,scale),1.);}
