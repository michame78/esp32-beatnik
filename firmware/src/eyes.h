#pragma once
#include <stdint.h>
#include <stdlib.h>

typedef struct { uint32_t since; int raw, stable; } Button;
static inline int pressed(Button *key,int down,uint32_t now) {
  if(down!=key->raw) { key->raw=down; key->since=now; }
  if(down==key->stable || (uint32_t)(now-key->since)<30) return 0;
  key->stable=down;
  return down;
}

typedef struct { int dx, dy, open, mood, tick; } Face;
static inline Face pose(uint32_t ms, int mood) {
  static const int x[] = {0, 13, 6, -13, -7, 0, 11, -9, 0};
  static const int y[] = {0, -4, 2, 0, 5, 0, -5, -2, 0};
  const int t=ms%12000, i=t/1500;
  int u=(t%1500)-1240;
  u=u<0?0:u;
  u=u*u*(780-2*u)/67600;
  int d=abs(t-2570);
  const int other[]={6310,6590,10500};
  for(int j=0;j<3;j++) if(abs(t-other[j])<d) d=abs(t-other[j]);
  Face f={x[i]+(x[i+1]-x[i])*u/260,y[i]+(y[i+1]-y[i])*u/260,
          d>=85?100:d*100/85,mood,(int)((ms/50)%120)};
  // Sleeping stays put; a laugh bounces, a shy glance looks down.
  if(mood==4) {f.dx=0;f.dy=3-abs((int)(ms%3000)-1500)/250;f.open=100;}
  if(mood==16) f.dy=abs((int)(ms%360)-180)/24-3;
  if(mood==14) {f.dy=5;f.dx/=2;}
  return f;
}
enum { MOODS=20 };
static inline int wave(int t,int n) {return n-abs(t%(4*n)-2*n);}
static inline int disk(int a,int b,int r) {return a*a+b*b<=r*r;}
// Bright upper rim, darker lower edge. Channels are native RGB565.
static inline uint16_t tint(uint16_t rgb,int b) {
  int v=212-b;
  return (uint16_t)((((rgb>>11)*v>>8)<<11)|((((rgb>>5)&63)*v>>8)<<5)|((rgb&31)*v>>8));
}
// Lower face moves less than the eyes, and stays visible during a blink.
static inline uint16_t muzzle(Face f,int x,int y,uint16_t ink) {
  int t=f.tick, m=f.mood, a=x-120-f.dx/3, u=abs(a);
  int b=y-128-f.dy/3, w=wave(t,6);
  if(u>74) return 0;
  // Paired peach ovals: wider than tall, with a bright centre.
  if(m==1 || m==7 || m==14 || m==16 || m==5) {
    int d=(u-57)*(u-57)+5*(b-10)*(b-10);
    if(d<155+w*5) return d<62 ? 0xfbf0:0xea6e;
  }
  if(m==9 && u>=36 && u<=59 && (abs(b-10+(u-36)/5)<2||abs(b-17-(u-36)/6)<2))return 0xfeb7;
  b-=25;
  a=a*10/11;u=abs(a);
  if(u>44 || abs(b)>32)return 0;
  int on=0;
  switch(m) {
    case 0: on=u<24 && abs(b-5+a*a/62+a/6-w/3)<3;break;
    case 1: case 5: case 8: case 16: {
      int v=b-(m==16?w:0), width=m==16?36:30;
      if(u>width)break;
      int top=-7-a*a/180, bottom=(m==16?23+w/2:15)-a*a/39;
      if(v<top||v>bottom)break;
      if(v<top+4 || v>bottom-4 || u>width-4)return ink;
      if((m==16||m==5) && disk(a-3,v-20,16))return v>10?0xfb14:0xfc19;
      if(m==8 && v<top+10)return 0xfffc;
      return 0x3008;
    }
    case 2: on=abs(a-4)<17 && abs(b-4+(a-4)*(a-4)/37-f.dx*a/64)<3;break;
    case 4: on=u<16 && abs(b-2+a*a/52)<3;break;
    case 6: case 17: {
      int r=m==6?14+w/3:12+wave(t,4);
      int q=b*(m==17?4:5)/6;
      if(!disk(a,q,r))return 0;
      if(!disk(a,q,r-4))return ink;
      return disk(a,q-r, r-2)?0xfb13:0x2807;
    }
    case 3: on=u<22 && abs(b)<3;break;
    case 7: case 9: case 14: {
      int size=m==14?12:17;
      on=u<2*size && abs(b-5+(u-size)*(u-size)/24)<3;

      break;
    }
    case 10: on=u<24 && abs(b+5-a*a/42-w/3)<3;break;
    case 11: on=u<31 && abs(b+6-u/2)<4;break;
    case 12: case 18: on=u<30 && abs(b-wave(a+60+t,5))<3;break;
    case 13: on=u<32 && (a+35)%9<6 && abs(b)<5+wave(t+u,4);break;
    case 15: on=u<23 && abs(b-a/4)<3;break;
    case 19: on=u<31 && abs(b-4+a*a/78+a/4)<4;
      if(a>8 && a<19 && b>=0 && b<18-a/2)return 0xfffc;
      break;
  }
  return on?ink:0;
}
// Only one ambient accent at a time; it rises and fades away from the face.
static inline uint16_t accent(int m,int t,int x,int y) {
  int age=t%60;
  if(m==4) {
    for(int i=0;i<2;i++) {
      int p=(age+30*i)%60, r=4+p/10;
      int a=x-162-p/4, b=y-74+p*2/3;
      if(p<54 && abs(a)<=r && abs(b)<=r && (abs(a+b)<2 || abs(b)>r-3))
        return p<40?0xd69f:0x7271;
    }
  }
  if(m==7 && age<43) {
    int a=abs(x-120-wave(t,5)), b=y-72+age*4/5;
    if(disk(a-3,b+2,4)||(b>=-2 && b<8 && 4*a<=3*(8-b)))return age<32?0xfc19:0xb1b1;
  }
  return 0;
}
static inline uint16_t pixel(Face f,int x,int y) {
  static const uint16_t ink[MOODS]={0xff65,0xff85,0x4fff,0xff03,0x955f,0xff86,0x67ff,0xfb15,
    0xffc7,0x9fe5,0x4dbf,0xfa42,0xc41f,0x3ff4,0xff99,0xff26,0xffab,0xe39f,0x87ff,0xff24};
  int s=x<120?-1:1, t=f.tick, m=f.mood;
  if(y<90 && (m==4 || m==7)) {
    uint16_t detail=accent(m,t,x,y);
    if(detail)return detail;
  }
  if(y>=98) {
    uint16_t lower=muzzle(f,x,y,ink[m]);
    if(lower || y>=141)return lower;
  }
  // Keep the gaze inside the circular bezel. Brows give narrow expressions height.
  int a=x-120-s*52-f.dx*2/3, b=y-92-f.dy;
  if(m==0 || m==1 || m==3 || m==14 || m==15 || m==16) {
    int lift=(m==15 && s<0)?9:0;
    int arch=b+32+lift-a*a/95-wave(t,6)/3;
    if(m==3) arch+=s*a/3;
    if(abs(a)<21 && abs(arch)<3)return tint(ink[m],18);
  }
  // The leading eye lifts and opens slightly during a sideways glance.
  int lead=s*f.dx;
  if((m==2 || m==5 || m==15) && lead>0) b=(b+lead/4)*100/(100+lead);
  b=b*9/10;
  if(!f.open || abs(a)>38 || abs(b)>43) return 0;
  b=b*100/f.open;
  if(abs(b)>43) return 0;
  int w=wave(t,6), u=abs(a), on=0;
  uint16_t color=ink[m];
  switch(m) {
    case 0: {
      int lid=-10-s*a/8+w/2+f.dy/2;
      on=disk(a,b,34) && b>lid;
      if(on && disk(a+16,b-lid-8,4))return 0xfffc;
      break;
    }
    case 1: on=u<33 && abs(b+12-a*a/39-w/2)<7; break;
    case 2: case 5: case 19: {
      if(m==5 && s<0 && t%40<26) {on=u<31 && abs(b+9-a*a/45)<5;break;}
      if(m==19 && s>0) {on=abs(u-abs(b))<6 && u+abs(b)<48;break;}
      int p=a-f.dx/2,q=b-f.dy/2;
      if(b< -31+f.dy/2)return 0;
      if(disk(p+9,q+12,6)||disk(p+1,q+3,2)) return 0xffff;
      on=disk(a,b,31+w/3) && !disk(p,q,13+w/3);break;
    }
    case 3: on=disk(a,b,36) && b>2-s*a/2+w/2; break;
    case 4: on=u<31 && abs(b-12+a*a/64)<5;break;
    case 6: on=disk(a,b,34) && !disk(a,b,19+w/2);break;
    case 7: {
      int beat=(t+12)%24;int grow=beat<4?4-beat:(beat>=6 && beat<9?9-beat:0);
      u=u*32/(32+grow);b=b*32/(32+grow);
      on=disk(u-14,b+10,16)||(b>=-10 && b<=30 && 4*u<=3*(30-b));
      if(on && disk(a+16,b+16,4))return 0xff5c;
      break;
    }
    case 8: { // four-point sparkle and two satellites
      int v=abs(b);on=(u+v<=33+w/2 && (u+3)*(v+3)<190+6*w);
      if(abs(a-21*s)+abs(b+24)<6-w/3 || abs(a+24*s)+abs(b-23)<6+w/3)return 0xffff;
      break;
    }
    case 9: on=2*u*u+3*b*b<2220 && abs(a-f.dx/2)>3+(27-abs(b))*(w+8)/28;break;
    case 10: {
      int drop=b-17-(t%22);
      if(disk(a-s*22,drop,5)||(drop<0 && drop>=-9 && 2*abs(a-s*22)<10+drop))return 0x85ff;
      on=disk(a,b+5,28) && b>-15+s*a/2 && b<15;break;
    }
    case 11: on=(u<28 && abs(b+12+s*a/3-w/3)<5)||(disk(a,b,30)&&b> -3-s*a/2 && u>4);break;
    case 12: {
      static const int cs[]={16,15,11,6,0,-6,-11,-15,-16,-15,-11,-6,0,6,11,15};
      int i=(t/2)%16,p=(a*cs[i]-b*cs[(i+4)%16])/16,q=(a*cs[(i+4)%16]+b*cs[i])/16;
      on=(disk(p,q,33)&&!disk(p,q,25)&&(p<0||q<0)) ||
         (disk(p-4,q,21)&&!disk(p-4,q,13)&&(p>4||q>0)) ||disk(p,q,8);break;
    }
    case 13: on=u<31 && abs(b)<28 && u+abs(b)<49 && (u>25||abs(b)>22||abs(b-wave(t,10)*2)<3);break;
    case 14:
      on=disk(a+s*6,b+6,21) && b>-14+w/2;break;
    case 15: on=u<33 && abs(b-s*a/6)<(s<0?6:15+w);break;
    case 16: on=u<30 && abs(s*a-12+abs(b-w))<7 && abs(b-w)<27;break;
    case 17: {
      int v=b-wave(t+(s>0?12:0),6);
      on=disk(a+9,v-14,12)||(a>=-4&&a<=3&&v>=-25&&v<=14)||(a>=0&&a<22&&abs(v+20-a/3)<6);break;
    }
    case 18: on=disk(a,b,32) && (u<4||abs(u-abs(b))<5||abs(b)<4);
      if(abs(a-s*20)+abs(b+27)<6+w/3)return 0xffff;
      break;
  }
  return on?tint(color,b):0;
}
// Draw without replacement. Exclude the last face across bag boundaries too.
static inline int pickMood(unsigned *seen,int last,uint32_t rnd) {
  const unsigned all=(1u<<MOODS)-1;
  if(*seen==all) *seen=0;
  unsigned pool=all & ~(*seen | (1u<<last));
  if(!pool) pool=all & ~(1u<<last);
  unsigned count=0;
  for(unsigned bits=pool;bits;bits&=bits-1) count++;
  unsigned skip=rnd%count;
  for(int m=0;m<MOODS;m++) if((pool&(1u<<m)) && skip--==0) {
    *seen|=1u<<m;
    return m;
  }
  return last;
}
typedef struct { Button button; uint32_t began; int held; } Control;
// 1 on short release, 2 once while held. Never advance on long release.
static inline int action(Control *k,int down,uint32_t now) {
  int was=k->button.stable;
  if(pressed(&k->button,down,now)) {k->began=now;k->held=0;}
  if(k->button.stable && !k->held && now-k->began>=900) {k->held=1;return 2;}
  return was && !k->button.stable && !k->held;
}
static inline Face transition(uint32_t elapsed, int from, int to, uint32_t age) {
  Face f=pose(elapsed,age<90?from:to);
  if(age<180) f.open=f.open*abs((int)age-90)/90;
  return f;
}