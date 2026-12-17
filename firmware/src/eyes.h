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

typedef struct { int dx, dy, open, mood; } Face;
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
          d>=85?100:d*100/85,mood};
  return f;
}
// Native RGB565. Moods 0..4 retain the original expressions; 5..7 are new.
static inline uint16_t pixel(Face f,int x,int y) {
  int side=x<120?-1:1;
  int a=x-120-side*55-f.dx, b=y-120-f.dy;
  if(abs(a)>36 || abs(b)>37 || !f.open) return 0;
  b=b*100/f.open;
  if(abs(b)>37) return 0;
  const int r=a*a+b*b;
  int on=0;
  switch(f.mood) {
    case 1: on=abs(a)<33 && abs(b+12-a*a/39)<7; break;
    case 2: on=r<32*32; break;
    case 3: on=r<36*36 && b>2-side*a/2; break;
    case 4: on=abs(a)<31 && abs(b-12+a*a/64)<5; break;
    case 5: on=side<0 ? (abs(a)<31 && abs(b+9-a*a/45)<5) : r<31*31; break;
    case 6: on=r<35*35 && r>20*20; break;
    case 7: {
      int xx=abs(a);
      on=(xx-14)*(xx-14)+(b+10)*(b+10)<=16*16 ||
         (b>=-10 && b<=30 && 4*xx<=3*(30-b));
      break;
    }
    default: on=r<36*36 && b>-10-side*a/8; break;
  }
  if(!on) return 0;
  if(f.mood==7) return (uint16_t)(0xf810 | (12<<5));
  return (uint16_t)(0xf800 | ((44-b/3)<<5) | 4);
}
static inline int nextMood(int current, uint32_t randomValue) {
  return (current+1+randomValue%7)%8;
}
static inline Face transition(uint32_t elapsed, int from, int to, uint32_t age) {
  Face f=pose(elapsed,age<90?from:to);
  if(age<180) f.open=f.open*abs((int)age-90)/90;
  return f;
}
