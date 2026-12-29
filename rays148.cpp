#include <cmath>
#include <algorithm>
// 3 bidirectional parity tests. Use a small non-axis offset to avoid shared-edge ties.
extern "C" void depths(int n,double *v,int m,double *t,double *out){
 for(int i=0;i<n;i++){
  double p[3]={v[3*i]+1.37e-7,v[3*i+1]-2.41e-7,v[3*i+2]+3.19e-7};
  double gap=1e6;
  for(int a=0;a<3;a++){
   int b=(a+1)%3,c=(a+2)%3,lo=0,hi=0;
   for(int j=0;j<m;j++){
    double *r=t+9*j,*s=r+3,*u=r+6;
    if((p[b]<r[b]&&p[b]<s[b]&&p[b]<u[b])||(p[b]>r[b]&&p[b]>s[b]&&p[b]>u[b]))continue;
    double x=s[b]-r[b],y=s[c]-r[c],z=u[b]-r[b],w=u[c]-r[c],d=x*w-y*z;
    if(fabs(d)<1e-14)continue;
    double f=((p[b]-r[b])*w-(p[c]-r[c])*z)/d,g=((p[c]-r[c])*x-(p[b]-r[b])*y)/d;
    if(f<0||g<0||f+g>1)continue;
    double h=r[a]+f*(s[a]-r[a])+g*(u[a]-r[a])-p[a];
    if(h>0)hi++;else lo++;
    gap=std::min(gap,fabs(h));
   }
   if(!(hi%2&&lo%2)){gap=0;break;}
  }
  out[i]=gap;
 }
}
