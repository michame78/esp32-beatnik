#include "../src/eyes.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
  for(int m=0;m<20;m++){
    Face f=pose(0,m); int lips=0;
    assert(pixel(f,120,128));
    for(int y=150;y<204;y++) for(int x=70;x<170;x++) lips+=!!pixel(f,x,y);
    assert(lips>90);
  }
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
  assert(!pixel(pose(0,5),68,105) && pixel(pose(0,5),172,105));
  assert(!pixel(pose(0,7),68,65) && pixel(pose(0,7),54,65));
  assert(pixel(pose(0,7),68,116) && !pixel(pose(0,7),83,116));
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