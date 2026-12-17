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
static Control key{};
static uint16_t frame[184][224];
static unsigned seen=1;
static int mood=0, previous=0;
static bool automatic=true;
static uint32_t changedAt, durationMs=3500, lastFrame;

void setup() {
  pinMode(9, INPUT_PULLUP);
  screen.init();
  screen.setRotation(0);
  screen.setColorDepth(16);
  screen.setSwapBytes(true);
  screen.fillScreen(0);
  changedAt=millis();
}

void loop() {
  const uint32_t now=millis();
  const int event=action(&key,digitalRead(9)==LOW,now);
  if(event || (automatic && now-changedAt>=durationMs)) {
    previous=mood;
    if(event==1) {
      automatic=false;
      mood=(mood+1)%MOODS;
    } else {
      if(event==2) {automatic=true;seen=1u<<mood;}
      mood=pickMood(&seen,mood,esp_random());
      durationMs=3500+esp_random()%3501;
    }
    changedAt=now;
  }
  if(now-lastFrame<25) { delay(2);return; }
  lastFrame=now;
  const Face f=transition(now,previous,mood,now-changedAt);
  static Face last={0,0,-1,-1,-1};
  if(f.dx!=last.dx || f.dy!=last.dy || f.open!=last.open || f.mood!=last.mood || f.tick!=last.tick) {
    for(int y=0;y<184;y++) for(int x=0;x<224;x++)
      frame[y][x]=pixel(f,x+8,y+28);
    screen.pushImage(8,28,224,184,&frame[0][0]);
    last=f;
  }
  delay(2);
}