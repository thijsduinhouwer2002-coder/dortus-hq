#include <bits/stdc++.h>
using namespace std;
struct P{
 float x,y,z;
 P operator+(P b)const{return {x+b.x,y+b.y,z+b.z};}
 P operator-(P b)const{return {x-b.x,y-b.y,z-b.z};}
 P operator*(float s)const{return {x*s,y*s,z*s};}
 float dot(P b)const{return x*b.x+y*b.y+z*b.z;}
 P unit()const{return *this*(1.f/sqrtf(dot(*this)+1e-18f));}
 P cross(P b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
};
float clip(float x){return min(1.f,max(0.f,x));}
struct Face{int a,b,c,col;};
struct Part{vector<P> pt,normal;vector<Face> f;P delta;};
using Model=vector<Part>;
Model load(string s){
 ifstream in(s+".bin",ios::binary);if(!in)throw runtime_error(s);
 Model m;int n,t;
 while(in.read((char*)&n,4)){
  Part a;in.read((char*)&t,4);in.read((char*)&a.delta,12);
  a.pt.resize(n);a.normal.resize(n);a.f.resize(t);
  in.read((char*)a.pt.data(),n*12);in.read((char*)a.f.data(),t*16);
  for(auto &f:a.f){
   P u=a.pt[f.a],v=a.pt[f.b],w=a.pt[f.c];P z=(v-u).cross(w-u).unit();
   for(int i:{f.a,f.b,f.c})a.normal[i]=a.normal[i]+z;
   if(s=="knight" && a.delta.z==49){
    P p=(u+v+w)*(1.f/3);float h=p.z/300,dx=fabsf(p.x);
    f.col=dx<5?0xfff0cc:0xff9d20;
    if(p.y<0&&fabsf(h-.88)<.043)f.col=(fabsf(dx-10)<2.9&&fabsf(h-.88)<.022)?0x63ffff:0x101b30;
    if(h<.786)f.col=0x203661;
   }
  }
  for(P &p:a.normal)p=p.unit();
  m.push_back(move(a));
 }
 return m;
}
float smooth(float x){x=clip(x);return x*x*(3-2*x);}
using B=unsigned char;
struct Pixel{float z;P norm;int c;};
int W;vector<B> bg;
void draw(Model &m,float ang,float t,float fade,B*out,int lane){
 int N=W;float c=cosf(ang),s=sinf(ang),q=1-.15f*t;
 auto turn=[&](P p){return P{p.x*c-p.y*s,p.x*s+p.y*c,p.z};};
 vector<Pixel> buf(N*N);
 for(auto &a:m){
  int nv=a.pt.size();vector<P> p(nv),ns(nv);
  for(int i=0;i<nv;i++){
   P b=turn(a.pt[i]+a.delta*t-P{0,0,150})*q;
   float z=1174+b.y*.988f-b.z*.153f;
   p[i]={N*(.5f+b.x*2.72222f/z),N*(.5f-(b.z*.988f+b.y*.153f)*2.72222f/z),1400-z};
   ns[i]=turn(a.normal[i]);
  }
  for(Face f:a.f){
   P A=p[f.a],D=p[f.b]-A,E=p[f.c]-A;
   float det=D.x*E.y-D.y*E.x;if(det>=-.00001f)continue;
   int x0=max(0,(int)ceilf(min({A.x,p[f.b].x,p[f.c].x}))),x1=min(N-1,(int)max({A.x,p[f.b].x,p[f.c].x}));
   int y0=max(0,(int)ceilf(min({A.y,p[f.b].y,p[f.c].y}))),y1=min(N-1,(int)max({A.y,p[f.b].y,p[f.c].y}));
   for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
    float u=((x-A.x)*E.y-(y-A.y)*E.x)/det,v=(D.x*(y-A.y)-D.y*(x-A.x))/det;
    if(u<0||v<0||u+v>1)continue;
    auto &b=buf[y*N+x];float z=A.z+u*D.z+v*E.z;
    if(z>b.z)b={z,(ns[f.a]*(1-u-v)+ns[f.b]*u+ns[f.c]*v).unit(),f.col};
   }
  }
 }
 const P key=P{-.54,-.58,.81}.unit(),rim=P{.68,.37,.53}.unit(),halfway=(key+P{0,-1,.16}).unit();
 for(int y=0;y<N;y++)for(int x=0;x<N;x++){
  int i=y*N+x;auto b=buf[i];int dest=3*((3*y+lane)*N+x);
  if(!b.c){
   float X=(x/(float)N-.5)*6,Y=(y/(float)N-.832)*32;
   float shade=1-.65f*expf(-X*X-Y*Y)*(1-.75f*t);
   for(int h=0;h<3;h++)out[dest+h]=bg[i*3+h]*shade*(.31f+.46f*smooth((y/float(N)-.59f)*7)) + 6+h*3;
   continue;
  }
  P n=b.norm;float oc=0;
  for(int r:{max(1,N/150),N/55,N/24})for(int j:{-1,0,1})for(int k:{-1,0,1}){
   if(!(j||k))continue;
   int px=x+j*r,py=y+k*r;if(px<0||px>=N||py<0||py>=N)continue;
   float dz=buf[py*N+px].z-b.z;
   if(dz>1&&dz<50)oc+=clip(dz/5)*(1-dz/50);
  }
  float light=(.65f+.47f*clip(n.dot(key))+.12f*n.z+.125f*clip(n.x))*(1-.033f*oc);
  float glare=powf(clip(n.dot(halfway)),32)*51+powf(clip(n.dot(rim)),4)*131+powf(1-clip(-n.y*.99f+n.z*.15f),4)*29;
  for(int h=0;h<3;h++){
   float albedo=(b.c>>(16-h*8))&255,base=(212-h*4)*(1-fade)+fade*albedo;
   out[dest+h]=clamp(base*light+glare*(.89f+.055f*h),0.f,255.f);
  }
 }
}
int main(int argc,char**argv){
 if(argc<6)return 1;
 W=atoi(argv[1]);int count=atoi(argv[2]);bg.resize(W*W*3);
 if(!ifstream("bg.rgb",ios::binary).read((char*)bg.data(),bg.size()))return 2;
 vector<Model> bank;for(int i=3;i<argc;i++)bank.push_back(load(argv[i]));
 vector<B> pixels(9*W*W);
 for(int i=0;i<count;i++){
 #pragma omp parallel for num_threads(2)
 for(int k=0;k<3;k++){
  float u=i/float(count),v=u-.034f*k;
  float t=smooth((v-.08f)/.30f)*(1-smooth((v-.55f)/.28f));
  float hue=smooth((v-.025f)/.12f);
  float ang=(-.48f+1.02f*smooth(u))*(k==1?-1:1);
  draw(bank[k],ang,t,hue,pixels.data(),k);
 }
 fwrite(pixels.data(),1,pixels.size(),stdout);
 }
}
