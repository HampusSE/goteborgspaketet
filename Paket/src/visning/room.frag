in vec2 coord;
uniform float ratio;
uniform sampler2D quay,shade;
uniform float neutral;
out vec4 outColor;
void main(){
 vec2 uv=vec2(coord.x,1.-coord.y);
 vec2 photo=vec2(.5+(uv.x-.5)*min(1.,ratio/1.49),mix(uv.y*1.36,.493+(uv.y-.362)*.787,smoothstep(.29,.44,uv.y)));
 vec3 c=texture(quay,photo).rgb;
 float blur=smoothstep(.55,.95,uv.y);
 c=mix(c,textureLod(quay,photo,3.8).rgb,.82*blur);
 c=mix(c,vec3(.997,.99,.966),.037+.68*smoothstep(.54,.91,uv.y));
 c=mix(c,vec3(.935,.945,.932)-.08*(uv.y-.5),neutral);
 vec2 t=coord;
 float s1=textureLod(shade,t,1.25).r;
 float s2=textureLod(shade,t,2.55).r;
 float s3=textureLod(shade,t,4.55).r;
 float s=(.46*s1+.43*s2+.11*s3)*(1.-neutral*.15);
 c*=1.-s*vec3(.365,.315,.235);
 outColor=vec4(c,1.);
}
