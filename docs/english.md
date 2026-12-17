[Česky](../README.md) · [Download ZIP](https://github.com/michame78/esp32-beatnik/archive/refs/heads/main.zip)

# Beatnik C3 • build guide

![Beatnik cycling through 20 expressions](beatnik.gif)

Beatnik is a USB-powered desk companion. The headphones are decorative. The eyes run locally on an ESP32-C3, with no phone, Wi-Fi or SD card. The animation uses the firmware renderer on a CAD model at an accelerated pace. **Prototype:** the firmware builds and the print projects slice, but physical fit and display operation have not yet been tested.

## Start on the bench

Use a 4 MB ESP32-C3 SuperMini (18 × 23 mm), a 1.28-inch round 240 × 240 GC9A01 SPI module with seven pins, seven short flexible wires and a USB-C data cable. Disconnect USB before soldering. Match the labels, not the physical order. SDA and SCL here carry SPI, not I²C.

| Display | VCC | GND | SCL | SDA | RES | DC | CS |
|---|---|---|---|---|---|---|---|
| SuperMini | 3V3 | GND | GPIO4 | GPIO3 | GPIO0 | GPIO10 | GPIO1 |

![Wiring by signal name](zapojeni.png)

Back up any existing firmware first. Open [firmware](../firmware/) in PlatformIO. Run `pio run` to build, then `pio run -t upload` with only the target board connected. Check the image before securing the display. A short press of BOOT **after startup** selects a fixed expression. Tap to cycle through all 20 expressions. Hold BOOT for 0.9 seconds to return to AUTO. The button is inside the finished enclosure.

## Choose one head and one print method

Measure the PCB behind the glass. Both heads assume a centred display. If the board differs, check the [fit samples](stavba.md#zkouska) first.

![Rear view: round PCB on the left, rectangular on the right](heads.png)

| PCB | Separate colour jobs: first plate | AMS Lite: complete project |
|---|---|---|
| A • round Ø39.5 mm | [Solo 1A](../EasyPrint/Solo-1A-cream.3mf) | [AMS A](../EasyPrint/AMS-A.3mf) |
| B • rectangular 36 × 44.5 mm | [Solo 1B](../EasyPrint/Solo-1B-cream.3mf) | [AMS B](../EasyPrint/AMS-B.3mf) |

**Recommended:** print one Solo head, then [graphite](../EasyPrint/Solo-2-graphite.3mf) and [red](../EasyPrint/Solo-3-red.3mf). No AMS required. Even with AMS Lite this avoids hundreds of filament changes. Open each file as a project in Bambu Studio, confirm your A1, 0.4 mm nozzle, plate and PLA, then slice and inspect supports. For other printers, use the [STLs](../EasyPrint/STL/).

![Five printed parts and assembled model](../EasyPrint/EasyPrint.png)

Dry-fit all five parts before applying adhesive. Secure the display at its edges, never by pressing on the glass. Mount the SuperMini on the rear shelf with USB-C facing out. Check plug clearance and leave enough wire to open the back. Use four small self-tapping screws for plastic (approximately 2 × 8 mm). Tighten gently by hand. The two locating pins on the body align the head; thin double-sided tape holds it in place. There is no battery charging circuit.

[Assembly details in Czech](../EasyPrint/README.md#montáž) · [Report a fit issue](https://github.com/michame78/esp32-beatnik/issues)