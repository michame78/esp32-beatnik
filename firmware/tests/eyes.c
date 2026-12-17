#include "../src/eyes.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
  Face a=pose(0,0);
  assert(pixel(a,65,123) && pixel(a,175,123));
  assert(!pixel(a,120,120));
  assert(!pixel(pose(2570,0),65,123));
  assert(pose(1500,0).dx!=0);
  for(int m=0;m<8;m++) {
    int count=0;
    for(int y=0;y<240;y++) for(int x=0;x<240;x++) if(pixel(pose(0,m),x,y)) {
      assert(x>=12 && x<228 && y>=70 && y<170);
      count++;
    }
    assert(count>300); printf("mode %d: %d pixels\n",m,count);
  }
  // Playful must wink rather than duplicate Chill. Heart notch, lobes and tip.
  assert(!pixel(pose(0,5),65,136) && pixel(pose(0,5),175,136));
  assert(!pixel(pose(0,7),65,100) && pixel(pose(0,7),51,100));
  assert(pixel(pose(0,7),65,146) && !pixel(pose(0,7),80,146));
  assert(transition(0,0,1,0).open==100);
  assert(transition(0,0,1,45).open==50);
  assert(transition(0,0,1,90).open==0);
  assert(transition(0,0,1,135).mood==1);
  assert(transition(0,0,1,180).open==100);
  unsigned seen=0; int mood=0;
  for(int n=0;n<7;n++) { int next=nextMood(mood,n); assert(next!=mood); seen|=1u<<next; }
  assert(seen==254);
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
