#include <Arduino.h>
#include <LovyanGFX.hpp>
#include "eyes.h"

class Screen : public lgfx::LGFX_Device {
  lgfx::Bus_SPI spi;
  lgfx::Panel_GC9A01 panel;
public:
  Screen() {
    auto bus=spi.config();
    bus.spi_host=SPI2_HOST;
    bus.spi_mode=0;
    bus.freq_write=40000000;
    bus.pin_sclk=4; bus.pin_mosi=3; bus.pin_miso=-1; bus.pin_dc=10;
    bus.spi_3wire=true;
    spi.config(bus);
    panel.setBus(&spi);
    auto cfg=panel.config();
    cfg.pin_cs=1; cfg.pin_rst=0;
    cfg.panel_width=240; cfg.panel_height=240;
    cfg.invert=true; cfg.rgb_order=false; cfg.readable=false;
    panel.config(cfg);
    setPanel(&panel);
  }
};

static Screen screen;
static Button key{};
static uint16_t frame[100][216];
static int selected=0; // 0: automatic, 1..5: fixed expression
static uint32_t start;

void setup() {
  pinMode(9, INPUT_PULLUP);
  screen.init();
  screen.setRotation(0);
  screen.setColorDepth(16);
  screen.setSwapBytes(true);
  screen.fillScreen(0);
  start=millis();
}

void loop() {
  const uint32_t now=millis();
  if(pressed(&key,digitalRead(9)==LOW,now)) {
    selected=(selected+1)%6;
    start=now;
  }
  const uint32_t elapsed=now-start;
  const Face f=pose(elapsed,selected?selected-1:(elapsed/6000)%5);
  static Face last={0,0,-1,-1};
  if(f.dx!=last.dx || f.dy!=last.dy || f.open!=last.open || f.mood!=last.mood) {
    for(int y=0;y<100;y++) for(int x=0;x<216;x++)
      frame[y][x]=pixel(f,x+12,y+70);
    screen.pushImage(12,70,216,100,&frame[0][0]);
    last=f;
  }
  delay(8);
}
