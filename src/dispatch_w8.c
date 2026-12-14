// Wave 8 dispatch. Derived from dispatch_w7.c. All new terms are off when g14=g17=g19=g23=0 and P is neutral.
// Genome slots reused: g14 topology (0 single bus, 1 A/B), g17 blocks per technology (0 = Wave 7 whole ports, 1/2/4),
// g19 MW rating of EACH bus (0 = unlimited), g23 engine top-up SOC threshold. g8 (brick) must be 0.
// Masks: 5 columns. 0,1 engines; 2 Wave 7 ports; 3 blocks (PV bits 0-3, wind 4-7, LFP 8-11, eLDES 12-15); 4 buses (bit0 A, bit1 B).
// V_elec: bus MWh; V_heat_hi: usable thermal MWh above cut-off; V_chem: metered LHV.
#include <stdint.h>
#include <math.h>
#include <string.h>
#define D 25
#define N 22
enum{TRANSFER_H,MINLOAD,WILLANS,PV_LIFE,WIND_LIFE,LFP_DECAY,FAN_CLEAN,NP};
// neutral P = {0,0,0,1,1,0,0}
static inline double upfrac(unsigned bits,int shift,int q){return q?__builtin_popcount((bits>>shift)&((1u<<q)-1))/(double)q:1;}
static inline double pos(double x){return x>0?x:0;}
static inline double min(double a,double b){return a<b?a:b;}
static inline double max(double a,double b){return a>b?a:b;}
static inline unsigned first(unsigned bits,int n){
 if(n>=__builtin_popcount(bits))return bits;
 unsigned a=0;
 while(n-->0 && bits){a|=bits&-bits;bits&=bits-1;}return a;
}
static void sim(const double*g,int nt,int ny,const int*lens,const double*x,const uint16_t*m,const double*P,int path,int adv,double*out,double*trace){
 const int k=g[7],brick=g[8],fuel=g[9],sat=g[22]==1?3:g[22]==1.3?4:5;
 const double cap[]={49*g[2],50*g[4]},rate[]={g[3],g[5]},eta[]={.85,brick?.98:g[6]},decay=1-pow(.99,1./24);
 const unsigned bits=(1u<<k)-1;
 const int topo=g[14],q=g[17];const double rbus=g[19]>0?g[19]:1e30;
 double strand[2]={0,0},fr0[2]={1,1};int oldbus=3;
 unsigned hot=brick?0:bits,prev=0;
 int det=path>=48,wi=det?(path>=50?1:2):path/24,fo=(path%24)/12,t=0;
 x+=8*nt*wi;m+=5*nt*(det?0:path%12);
 double s[2]={0,0};
 for(int y=0;y<ny;y++){
  double*z=out+N*y;
  for(int j=0;j<lens[y];j++,t++){
   const double*a=x+t*8;
   unsigned ok=adv&&!det?m[5*t+2]:15,bl=65535,bu=3;
   if(adv&&!det&&q){ok|=7;bl=m[5*t+3];}
   if(adv&&!det&&topo){bu=m[5*t+4]&3;ok=(ok&7)|(bu?8:0);}
   double fr[]={upfrac(bl,8,q),upfrac(bl,12,q)};
   double der=a[2],unit=10*der,fan=(adv||P[FAN_CLEAN])?.02+.2*(1-der):0;
   unsigned up=bits&m[5*t+fo];
   if(det){
    int lost=(path>=50 && unit>9.00000001)?0:1+path%2;
    up=first(bits,k>lost?k-lost:0);
   }
   int live=(ok&8)!=0;
   if(!live)up=0;
   double pv=(ok&1)?P[PV_LIFE]*upfrac(bl,0,q)*(a[0]*g[0]+a[sat]*g[21]):0;
   double wind=(ok&2)?P[WIND_LIFE]*upfrac(bl,4,q)*(a[1]*g[1]+a[7]*g[24]):0;
   double through=topo?rbus*__builtin_popcount(bu):rbus,can=min(50,through);
   // each newly lost bus drops half the load until its feeders transfer
   if(topo&&bu)can=min(can,50-25*P[TRANSFER_H]*__builtin_popcount(oldbus&~bu));
   if(topo)oldbus=bu;
   double dir=live?min(can,pv+wind):0,load=can-dir,shut=50-can;
   for(int b=0;b<2;b++){
    if(fr[b]<fr0[b])strand[b]+=(s[b]-strand[b])*(1-fr[b]/fr0[b]);
    else if(fr[b]>fr0[b])strand[b]*=(1-fr[b])/(1-fr0[b]);
    fr0[b]=fr[b];
   }
   double frac=(pv+wind)>0?dir/(pv+wind):0,ex[]={pv*(1-frac),wind*(1-frac)};
   double old[]={s[0],s[1]},loss=brick?s[1]*decay:0,loss0=s[0]*P[LFP_DECAY];
   s[1]-=loss;s[0]-=loss0;strand[0]*=1-P[LFP_DECAY];
   double capeq=cap[0]+cap[1]*(brick?.38:1),store=s[0]+s[1]*(brick?.38:1);
   double soc=capeq>0?store/capeq:0;
   double ch[]={0.,0.},dis[]={0.,0.};
   int outage=up!=bits,cd=g[12],dd=((int)g[13])^(outage&&g[20]);
   unsigned ready=hot&up;
   double avail=unit*__builtin_popcount(ready);
   double bay=pos(through-dir);
   if(live && dir==can){
    for(int l=0;l<2;l++){
     int b=cd^l;
     if(!cap[b]||(!b&&!(ok&4)))continue;
     double room=min(bay,min(rate[b]*fr[b],pos(cap[b]*fr[b]-(s[b]-strand[b]))/eta[b]));
     for(int u=0;u<2;u++)if((int)g[10+b]&(1<<u)){
      double v=min(room,ex[u]);ex[u]-=v;room-=v;bay-=v;ch[b]+=v;s[b]+=v*eta[b];
     }
    }
   }
   double hold=g[outage?16:15],budget=pos(store-hold*capeq);
   if(live&&load>0){
    for(int pass=0;pass<2;pass++){
     double draw=pass?pos(load-avail*(1-fan)):min(load,budget);
     for(int l=0;l<2&&draw>1e-12;l++){
      int b=dd^l;
      if((b&&brick)||(!b&&!(ok&4)))continue;
      double v=min(draw,min(pos(s[b]-strand[b]),pos(rate[b]*fr[b]-dis[b])));
      s[b]-=v;dis[b]+=v;load-=v;draw-=v;
     }
    }
   }
   double gross=0,heat=0,chem=0,pen=0,del=0,trim=0,dump=0,fs=0,hs=0;
   int starts=0;
   if(k){
    double top=0;
    if(g[23]>0&&soc<g[23]&&load>1e-10&&dis[0]<1e-9&&(ok&4)&&live)
     top=min(pos(through-can),min(rate[0]*fr[0],pos(cap[0]*fr[0]-(s[0]-strand[0]))/eta[0]));
    double want=min((pos(load)+top)/(1-fan),avail);
    int n=want>1e-10?(int)ceil(want/unit-1e-12):0;
    unsigned on=first(ready,n);
    int warm=soc<=g[18]||outage||load>1e-9;
    double eff=brick?.40:.45;
    if(brick&&!fuel){
     // Start and standby also draw from the thermal reservoir. Respect minimum load.
     while(n>0){
      double need=(.5*__builtin_popcount(on&~prev)+.25*n*unit)/.38;
      if(s[1]>=need)break;
      on=first(ready,--n);
     }
    }
    starts=__builtin_popcount(on&~prev);
    double debit=.5*starts+.05*__builtin_popcount(ready&~on);
    double ml=(brick||adv)?.25:P[MINLOAD];
    gross=ml>0?max(min(want,n*unit),ml*unit*n):want;
    debit+=P[WILLANS]*pos(n*unit-gross);
    if(brick){
     if(!fuel){
      gross=min(gross,pos(s[1]*.38-.5*starts));
      debit=min(debit,pos(s[1]*.38-gross));
     }
     hs=min(s[1],gross/.38);s[1]-=hs;
     double aux=min(s[1],debit/.38);s[1]-=aux;
     heat=hs+aux;trim=pos(gross-.38*hs)/eff;
     pen=pos(debit-.38*aux)/eff;
     if(!fuel){trim=0;pen=0;}
    }else{trim=gross/eff;pen=debit/eff;}
    chem=trim+pen;
    del=min(pos(load),gross*(1-fan));dump=pos(gross*(1-fan)-del);
    if(top>0){double v=min(top,dump);dump-=v;ch[0]+=v;s[0]+=v*eta[0];}
    fs=pos(del-hs*.38*(1-fan));
    hot=warm&&(fuel||s[1]>.5/.38)?bits:on;prev=on;
    z[14]=max(z[14],fabs(gross+debit-heat*.38-chem*eff));
   }
   double miss=pos(load-del)+shut,spill=ex[0]+ex[1];
   double r=fabs(pv+wind+dis[0]+dis[1]+gross-(50-miss)-ch[0]-ch[1]-spill-dump-fan*gross);
   for(int b=0;b<2;b++){
    r=max(r,fabs(old[b]+eta[b]*ch[b]-dis[b]-(b?loss+heat:loss0)-s[b]));
    r=max(r,max(-s[b],s[b]-cap[b]));
   }
   z[0]+=miss;z[1]+=miss>1e-9;z[2]+=pv;z[3]+=wind;z[4]+=fs;z[5]+=gross;z[6]+=heat;
   z[7]+=chem;z[8]+=pen;z[9]+=spill;z[10]+=dump;z[11]+=fan*gross;z[12]+=loss+loss0;z[13]+=starts;
   z[14]=max(z[14],r);
   if(path<50||unit<=9.00000001)z[15]=max(z[15],miss);
   z[16]+=ch[0];z[17]+=ch[1];z[18]+=dis[0];z[19]+=dis[1];z[20]+=!live;z[21]+=dir;
   if(trace){
    double v[]={miss,s[0],s[1],chem,gross,spill,dump,ch[0],ch[1],dis[0],dis[1],fan*gross,heat,pen,loss,fs};
    memcpy(trace+t*16,v,sizeof(v));
   }
  }
 }
}
void evaluate(int b,int n,int ny,const int*l,const double*x,const uint16_t*m,const double*P,const double*g,double*z,int adv,int threads){
#pragma omp parallel for schedule(dynamic,2) num_threads(threads)
 for(int i=0;i<b*52;i++){
  int p=i%52;const double*v=g+(i/52)*D;
  if(!v[7]&&p<48&&(p%24>=12||(!adv&&p%12)))continue;
  sim(v,n,ny,l,x,m,P,p,adv,z+(size_t)i*ny*N,NULL);
 }
}
void probe(const double*g,int n,const double*x,const uint16_t*m,const double*P,double*z,double*trace,int adv){
 sim(g,n,1,&n,x,m,P,0,adv,z,trace);
}
