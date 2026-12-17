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
// One clock for both lids. Interpolate a short glance, then hold the gaze.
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
// Native RGB565. The desktop preview and the device share these exact pixels.
static inline uint16_t pixel(Face f,int x,int y) {
  int side=x<120?-1:1;
  int a=x-120-side*55-f.dx, b=y-120-f.dy;
  if(abs(a)>36 || abs(b)>37 || !f.open) return 0;
  b=b*100/f.open;
  if(abs(b)>37) return 0;
  const int r=a*a+b*b;
  int on=0;
  switch(f.mood) {
    case 1: on=abs(a)<33 && abs(b+12-a*a/39)<7; break; // happy
    case 2: on=r<32*32; break;                          // curious
    case 3: on=r<36*36 && b>2-side*a/2; break;          // focused
    case 4: on=abs(a)<31 && abs(b-12+a*a/64)<5; break; // dozing
    default: on=r<36*36 && b>-10-side*a/8; break;       // chill
  }
  if(!on) return 0;
  return (uint16_t)(0xf800 | ((44-b/3)<<5) | 4);
}
