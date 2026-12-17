#include "../src/eyes.h"
#include <stdio.h>
int main(void){
 int maxr=0, miny=240,maxy=0,bad=0;
 for(int m=0;m<MOODS;m++){int peak=0,px=0,py=0; for(int t=0;t<12000;t+=50){
  Face f=pose(t,m);
  for(int y=0;y<240;y++)for(int x=0;x<240;x++)if(pixel(f,x,y)){
    int r=(x-120)*(x-120)+(y-120)*(y-120);
    if(r>peak){peak=r;px=x;py=y;} if(r>maxr)maxr=r;
    if(y<miny)miny=y;
    if(y>maxy)maxy=y;
    if(x<8||x>=232||y<28||y>=212||r>112*112)bad++;
  }
 }
 if(peak>12544)printf("m%d (%d,%d) %d\n",m,px,py,peak);}
 printf("max radius squared %d, y %d..%d, unsafe %d\n",maxr,miny,maxy,bad);
 return bad!=0 || miny>45;
}
