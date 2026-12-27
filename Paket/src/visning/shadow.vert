layout(location=0) in vec3 position;
uniform vec3 center,fit;
uniform vec2 angle,offset;
out float h;
void main(){
 float a=angle.x,b=angle.y;
 vec3 p=position-center;
 float height=max(position.y,0.);
 float side=p.x*cos(a)-p.z*sin(a);
 float depth=p.x*sin(a)+p.z*cos(a);
 float floorY=-center.y*cos(b)-depth*sin(b);
 vec2 floorUV=vec2(side+.52*height,floorY+sin(b)*height*.43);
 gl_Position=vec4(floorUV*fit.xy+offset,0.,1.);
 h=smoothstep(.03,.17,b)*(1.-smoothstep(1.05,1.52,b));
}
