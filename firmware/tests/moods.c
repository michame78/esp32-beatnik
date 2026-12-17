#include "../src/eyes.h"
#include <stdio.h>
int main(void) {
  FILE *fp=fopen("moods.raw","wb");
  if(!fp) return 1;
  const int moods[]={2,7,4,16,5,9};
  for(int n=0;n<60;n++) for(int m=0;m<6;m++) {
    Face f=pose(n*50,moods[m]);
    for(int y=0;y<240;y++) for(int x=0;x<240;x++) {
      uint16_t p=pixel(f,x,y);
      fputc(((p>>11)&31)*255/31,fp);
      fputc(((p>>5)&63)*255/63,fp);
      fputc((p&31)*255/31,fp);
    }
  }
  return fclose(fp)!=0;
}