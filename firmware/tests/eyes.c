#include "../src/eyes.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
  Face a=pose(0,0);
  assert(pixel(a,65,123) && pixel(a,175,123));
  assert(!pixel(a,120,120));
  assert(!pixel(pose(2570,0),65,123));
  assert(pose(1500,0).dx!=0);
  for(int m=0;m<5;m++) {
    int count=0;
    for(int y=0;y<240;y++) for(int x=0;x<240;x++) if(pixel(pose(0,m),x,y)) {
      assert(x>=12 && x<228 && y>=70 && y<170);
      count++;
    }
    assert(count>300); printf("mode %d: %d pixels\n",m,count);
  }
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
