#include "../src/eyes.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
  for(int m=0;m<20;m++){
    Face f=pose(0,m); int lips=0;
    for(int x=114;x<=126;x++) for(int y=124;y<=132;y++) assert(!pixel(f,x,y));
    for(int y=134;y<204;y++) for(int x=70;x<170;x++) lips+=!!pixel(f,x,y);
    assert(lips>90);
  }
  assert(pose(1500,4).dx==0 && pose(2570,4).open==100);
  assert(accent(4,0,162,74) && !accent(4,20,162,74));
  assert(accent(7,0,115,72) && !accent(7,43,115,72));
  assert(pose(0,16).dy!=pose(180,16).dy);
  Face a=pose(0,0);
  assert(pixel(a,68,90) && pixel(a,172,90));
  assert(!pixel(a,120,87));
  assert(!pixel(pose(2570,0),68,90));
  assert(pose(1500,0).dx!=0);
  uint32_t hashes[20]={0};
  for(int m=0;m<20;m++) {
    int count=0;
    for(int y=0;y<240;y++) for(int x=0;x<240;x++) if(pixel(pose(0,m),x,y)) {
      assert(x>=8 && x<232 && y>=28 && y<212);
      hashes[m]=(hashes[m]*16777619u) ^ (pixel(pose(0,m),x,y)+240*y+x);
      count++;
    }
    for(int j=0;j<m;j++) if(hashes[j]==hashes[m]) return 10+m;
    assert(count>300); printf("mode %d: %d pixels\n",m,count);
  }
  // Playful must wink rather than duplicate Chill. Heart notch, lobes and tip.
  assert(!pixel(pose(0,5),68,110) && pixel(pose(0,5),172,110));
  assert(!pixel(pose(0,7),68,70) && pixel(pose(0,7),54,70));
  assert(pixel(pose(0,7),68,121) && !pixel(pose(0,7),83,121));
  assert(transition(0,0,1,0).open==100);
  assert(transition(0,0,1,45).open==50);
  assert(transition(0,0,1,90).open==0);
  assert(transition(0,0,1,135).mood==1);
  assert(transition(0,0,1,180).open==100);
  assert(MOODS==20);
  for(int seed=0;seed<80;seed++) {
    unsigned seen=1; int mood=0;
    for(int i=1;i<=100;i++) {
      int old=mood;
      mood=pickMood(&seen,mood,(unsigned)seed*431u+i);
      assert(old!=mood && mood>=0 && mood<MOODS);
      if(i%20==19) assert(seen==(1u<<MOODS)-1);
    }
  }
  Control k={0};
  assert(action(&k,1,1)==0 && action(&k,1,40)==0);
  assert(!action(&k,0,65) && action(&k,0,98)==1);
  assert(!action(&k,1,100) && !action(&k,1,140));
  assert(action(&k,1,1050)==2 && !action(&k,1,3000));
  assert(!action(&k,0,3100) && !action(&k,0,3140));
  Button key={0};
  assert(!pressed(&key,1,100));
  assert(!pressed(&key,0,110));
  assert(!pressed(&key,1,120));
  assert(pressed(&key,1,155));
  assert(!pressed(&key,1,900));
  assert(!pressed(&key,0,990));
  assert(!pressed(&key,0,1030));
  assert(!pressed(&key,1,UINT32_MAX-14));
  assert(pressed(&key,1,18));
  return 0;
}