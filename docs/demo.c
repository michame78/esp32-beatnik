// Render the same RGB565 pixels as Eyes 0.2. Shorter holds for the README.
#include "../firmware/src/eyes.h"
#include <stdio.h>
int main(void) {
  FILE *out=fopen("demo.raw","wb");
  if(!out) return 1;
  for(int n=0;n<320;n++) {
    int mood=n/40;
    Face f=transition(n*40,(mood+7)%8,mood,(n%40)*40);
    for(int y=0;y<240;y++) for(int x=0;x<240;x++) {
      uint16_t p=pixel(f,x,y);
      fputc((p>>11)*255/31,out);
      fputc(((p>>5)&63)*255/63,out);
      fputc((p&31)*255/31,out);
    }
  }
  return fclose(out)!=0;
}
