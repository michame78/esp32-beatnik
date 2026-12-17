#include "../src/eyes.h"
#include <stdio.h>
int main(void) {
  FILE *fp=fopen("eyes.raw","wb");
  if(!fp) return 1;
  for(int m=0;m<MOODS;m++) {
    Face f=pose(0,m);
    for(int y=0;y<240;y++) for(int x=0;x<240;x++) {
      uint16_t p=pixel(f,x,y);
      fputc(((p>>11)&31)*255/31,fp);
      fputc(((p>>5)&63)*255/63,fp);
      fputc((p&31)*255/31,fp);
    }
  }
  return fclose(fp)!=0;
}