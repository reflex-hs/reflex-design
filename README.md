# Reflex Design

Open isometric illustrations of hardware, devices and security concepts — **43 parts and 4 hero scenes**, drawn on one shared grid and palette, plus the tokens and scripts that make them.

Made by [Reflex Hardware Security](https://reflex-hs.jp). Artwork licensed under **[CC BY 4.0](LICENSE)** — use it anywhere, including commercially, as long as you give credit. Scripts under [MIT](LICENSE-CODE).

![A circuit board wired through a UART adapter to a laptop](svg/scenes/hero-uart-debug.svg)

## Contents

- [Gallery](#gallery)
- [Use it](#use-it)
- [Credit (required)](#credit-required)
- [Design tokens](#design-tokens)
- [Regenerate](#regenerate)
- [License](#license)
- [日本語](#日本語)

## Gallery

Every part is a self-contained SVG (200 × 180, no external references or scripts) with PNG exports at 1x and 2x. Scenes are 720 × 240.

### Scenes

**`hero-uart-debug`** — A circuit board wired through a UART adapter to a laptop  
![A circuit board wired through a UART adapter to a laptop](svg/scenes/hero-uart-debug.svg)

**`hero-firmware-analysis`** — Dumping a SPI flash and finding a bug in the firmware  
![Dumping a SPI flash and finding a bug in the firmware](svg/scenes/hero-firmware-analysis.svg)

**`hero-ai-device-test`** — Fault injection and probing on an AI accelerator board  
![Fault injection and probing on an AI accelerator board](svg/scenes/hero-ai-device-test.svg)

**`hero-iot-to-cloud`** — IoT devices, router, cloud and server under a shield  
![IoT devices, router, cloud and server under a shield](svg/scenes/hero-iot-to-cloud.svg)

### Boards & chips (9)

![Boards & chips contact sheet](docs/contact-boards.png)

| Name | What it shows | SVG | PNG |
|---|---|---|---|
| `pcb` | Circuit board with a UART header | [svg](svg/boards/pcb.svg) | [1x](png/boards/pcb.png) · [2x](png/boards/pcb@2x.png) |
| `pcb-hacked` | Compromised circuit board (dark / alert variant) | [svg](svg/boards/pcb-hacked.svg) | [1x](png/boards/pcb-hacked.png) · [2x](png/boards/pcb-hacked@2x.png) |
| `mcu` | Microcontroller (QFP) | [svg](svg/boards/mcu.svg) | [1x](png/boards/mcu.png) · [2x](png/boards/mcu@2x.png) |
| `soc` | Application SoC (BGA) with a metal lid | [svg](svg/boards/soc.svg) | [1x](png/boards/soc.png) · [2x](png/boards/soc@2x.png) |
| `spi-flash` | SPI flash chip (SOIC-8) with a test clip | [svg](svg/boards/spi-flash.svg) | [1x](png/boards/spi-flash.png) · [2x](png/boards/spi-flash@2x.png) |
| `i2c-eeprom` | I2C EEPROM (DIP-8) on a breakout board | [svg](svg/boards/i2c-eeprom.svg) | [1x](png/boards/i2c-eeprom.png) · [2x](png/boards/i2c-eeprom@2x.png) |
| `emmc` | eMMC lifted for a chip-off read | [svg](svg/boards/emmc.svg) | [1x](png/boards/emmc.png) · [2x](png/boards/emmc@2x.png) |
| `fpga` | FPGA with a grid of logic blocks | [svg](svg/boards/fpga.svg) | [1x](png/boards/fpga.png) · [2x](png/boards/fpga@2x.png) |
| `secure-element` | TPM / secure element | [svg](svg/boards/secure-element.svg) | [1x](png/boards/secure-element.png) · [2x](png/boards/secure-element@2x.png) |

### Interfaces & tools (11)

![Interfaces & tools contact sheet](docs/contact-tools.png)

| Name | What it shows | SVG | PNG |
|---|---|---|---|
| `uart-adapter` | USB-UART adapter with probe wires | [svg](svg/tools/uart-adapter.svg) | [1x](png/tools/uart-adapter.png) · [2x](png/tools/uart-adapter@2x.png) |
| `jtag-debugger` | JTAG / SWD debugger with a ribbon cable | [svg](svg/tools/jtag-debugger.svg) | [1x](png/tools/jtag-debugger.png) · [2x](png/tools/jtag-debugger@2x.png) |
| `logic-analyzer` | Logic analyzer with a waveform | [svg](svg/tools/logic-analyzer.svg) | [1x](png/tools/logic-analyzer.png) · [2x](png/tools/logic-analyzer@2x.png) |
| `oscilloscope` | Oscilloscope with a probe | [svg](svg/tools/oscilloscope.svg) | [1x](png/tools/oscilloscope.png) · [2x](png/tools/oscilloscope@2x.png) |
| `multimeter` | Multimeter with test leads | [svg](svg/tools/multimeter.svg) | [1x](png/tools/multimeter.png) · [2x](png/tools/multimeter@2x.png) |
| `soldering-iron` | Soldering iron on its stand | [svg](svg/tools/soldering-iron.svg) | [1x](png/tools/soldering-iron.png) · [2x](png/tools/soldering-iron@2x.png) |
| `hook-clips` | Test hook clips on chip legs | [svg](svg/tools/hook-clips.svg) | [1x](png/tools/hook-clips.png) · [2x](png/tools/hook-clips@2x.png) |
| `jumper-wires` | Breadboard with jumper wires | [svg](svg/tools/jumper-wires.svg) | [1x](png/tools/jumper-wires.png) · [2x](png/tools/jumper-wires@2x.png) |
| `usb-cable` | USB cable (USB-C and USB-A plugs) | [svg](svg/tools/usb-cable.svg) | [1x](png/tools/usb-cable.png) · [2x](png/tools/usb-cable@2x.png) |
| `glitcher` | Voltage-glitch / fault-injection board | [svg](svg/tools/glitcher.svg) | [1x](png/tools/glitcher.png) · [2x](png/tools/glitcher@2x.png) |
| `laptop` | Laptop showing a waveform | [svg](svg/tools/laptop.svg) | [1x](png/tools/laptop.png) · [2x](png/tools/laptop@2x.png) |

### Devices (11)

![Devices contact sheet](docs/contact-devices.png)

| Name | What it shows | SVG | PNG |
|---|---|---|---|
| `router` | Router / IoT gateway | [svg](svg/devices/router.svg) | [1x](png/devices/router.png) · [2x](png/devices/router@2x.png) |
| `ip-camera` | IP camera | [svg](svg/devices/ip-camera.svg) | [1x](png/devices/ip-camera.png) · [2x](png/devices/ip-camera@2x.png) |
| `smart-speaker` | Smart speaker | [svg](svg/devices/smart-speaker.svg) | [1x](png/devices/smart-speaker.png) · [2x](png/devices/smart-speaker@2x.png) |
| `smart-lock` | Smart lock with keypad | [svg](svg/devices/smart-lock.svg) | [1x](png/devices/smart-lock.png) · [2x](png/devices/smart-lock@2x.png) |
| `ev-charger` | EV charger | [svg](svg/devices/ev-charger.svg) | [1x](png/devices/ev-charger.png) · [2x](png/devices/ev-charger@2x.png) |
| `drone` | Drone | [svg](svg/devices/drone.svg) | [1x](png/devices/drone.png) · [2x](png/devices/drone@2x.png) |
| `robot-arm` | Robot arm | [svg](svg/devices/robot-arm.svg) | [1x](png/devices/robot-arm.png) · [2x](png/devices/robot-arm@2x.png) |
| `car-ecu` | Car ECU | [svg](svg/devices/car-ecu.svg) | [1x](png/devices/car-ecu.png) · [2x](png/devices/car-ecu@2x.png) |
| `medical-device` | Patient monitor (medical device) | [svg](svg/devices/medical-device.svg) | [1x](png/devices/medical-device.png) · [2x](png/devices/medical-device@2x.png) |
| `smartphone` | Smartphone | [svg](svg/devices/smartphone.svg) | [1x](png/devices/smartphone.png) · [2x](png/devices/smartphone@2x.png) |
| `wearable` | Smartwatch / wearable | [svg](svg/devices/wearable.svg) | [1x](png/devices/wearable.png) · [2x](png/devices/wearable@2x.png) |

### Infra & AI (4)

![Infra & AI contact sheet](docs/contact-infra.png)

| Name | What it shows | SVG | PNG |
|---|---|---|---|
| `server` | Server rack | [svg](svg/infra/server.svg) | [1x](png/infra/server.png) · [2x](png/infra/server@2x.png) |
| `gpu-card` | GPU / compute card | [svg](svg/infra/gpu-card.svg) | [1x](png/infra/gpu-card.png) · [2x](png/infra/gpu-card@2x.png) |
| `ai-accelerator` | AI accelerator chip with HBM stacks | [svg](svg/infra/ai-accelerator.svg) | [1x](png/infra/ai-accelerator.png) · [2x](png/infra/ai-accelerator@2x.png) |
| `cloud` | Cloud with connected devices | [svg](svg/infra/cloud.svg) | [1x](png/infra/cloud.png) · [2x](png/infra/cloud@2x.png) |

### Security concepts (8)

![Security concepts contact sheet](docs/contact-security.png)

| Name | What it shows | SVG | PNG |
|---|---|---|---|
| `shield-lock` | Shield with a padlock | [svg](svg/security/shield-lock.svg) | [1x](png/security/shield-lock.png) · [2x](png/security/shield-lock@2x.png) |
| `padlock-key` | Padlock and key | [svg](svg/security/padlock-key.svg) | [1x](png/security/padlock-key.png) · [2x](png/security/padlock-key@2x.png) |
| `bug` | Bug | [svg](svg/security/bug.svg) | [1x](png/security/bug.png) · [2x](png/security/bug@2x.png) |
| `scan` | Magnifier scanning a chip | [svg](svg/security/scan.svg) | [1x](png/security/scan.png) · [2x](png/security/scan@2x.png) |
| `firmware-file` | Firmware image file | [svg](svg/security/firmware-file.svg) | [1x](png/security/firmware-file.png) · [2x](png/security/firmware-file@2x.png) |
| `flash-bin` | Firmware dump file (flash.bin) | [svg](svg/security/flash-bin.svg) | [1x](png/security/flash-bin.png) · [2x](png/security/flash-bin@2x.png) |
| `warning` | Warning sign | [svg](svg/security/warning.svg) | [1x](png/security/warning.png) · [2x](png/security/warning@2x.png) |
| `certificate` | Certificate / compliance document | [svg](svg/security/certificate.svg) | [1x](png/security/certificate.png) · [2x](png/security/certificate@2x.png) |

On dark backgrounds the artwork keeps its colors (see [docs/contact-security-dark.png](docs/contact-security-dark.png)).

## Use it

- **Web / Markdown**: link the SVG directly, e.g. `![](svg/tools/logic-analyzer.svg)`, or copy it inline. The SVGs are self-contained, so they also render in GitHub READMEs.
- **Slides / docs**: use the PNGs in `png/<category>/` (`name.png` = 1x, `name@2x.png` = 2x, transparent background).
- **Figma / Illustrator**: drag the SVG in; shapes stay editable.
- Pick sizes, spacing and backgrounds with the [usage guide](docs/usage.md). Keep the artwork's own colors; don't recolor single parts so they drift from the set.

## Credit (required)

CC BY 4.0 asks you to give credit, link the license, and say if you changed anything. Put a line like this near the artwork, in the footer, or in your credits page:

```text
Illustrations: Reflex Design by Reflex Hardware Security (https://github.com/reflex-hs/reflex-design), CC BY 4.0
```

If you modified them:

```text
Illustrations adapted from Reflex Design by Reflex Hardware Security (https://github.com/reflex-hs/reflex-design), CC BY 4.0. Changes: recolored, cropped.
```

HTML:

```html
Illustrations: <a href="https://github.com/reflex-hs/reflex-design">Reflex Design</a> by Reflex Hardware Security,
<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>
```

The company name and logo are trademarks and are not licensed for other uses — see [TRADEMARKS.md](TRADEMARKS.md). Please don't present your work as made or endorsed by Reflex.

## Design tokens

| File | What |
|---|---|
| [`tokens/palette.json`](tokens/palette.json) | Brand colors, the nine isometric tones (top / left / right faces), gradients, wire colors, stroke rules, typography |
| [`tokens/tokens.css`](tokens/tokens.css) | The same values as CSS custom properties (`--rx-primary`, `--rx-tone-lav-top`, `--rx-grad-chip`, ...) plus a `[data-theme="dark"]` block |
| [`docs/usage.md`](docs/usage.md) | Grid, sizes, spacing, light/dark backgrounds, typography, do / don't |

Typography: **Noto Sans JP** (300/400/500) for text and **JetBrains Mono** (400/500) for code and labels — both under the SIL Open Font License, loaded from Google Fonts. They are not bundled here.

## Regenerate

Everything is drawn by Python (standard library only); PNGs and contact sheets use headless Chrome / Chromium.

```sh
python3 scripts/build.py          # svg/<category>/<name>.svg + catalog.json
python3 scripts/tokens_css.py     # tokens/tokens.css from tokens/palette.json
python3 scripts/export_png.py     # png/<category>/<name>.png and @2x (needs Chrome; set CHROME=... if needed)
python3 scripts/contact_sheet.py  # docs/contact-<category>.png  (add --dark for a dark sheet)
python3 scripts/check.py          # parse / self-contained / credit / PNG checks (also run in CI)
```

| Script | Role |
|---|---|
| `scripts/iso.py` | The canvas: 2:1 isometric projection, `box`, `cyl`, `rod`, `plate`, face transforms, palette |
| `scripts/parts_*.py` | One module per category; each part is one function drawn around the origin |
| `scripts/scenes.py` | Hero compositions built from the parts |

Add a part: write a function in the right `parts_*.py`, add it to that module's `PARTS`, run the commands above, and look at the contact sheet.

## License

- Artwork (`svg/`, `png/`, `docs/*.png`), tokens and docs: [CC BY 4.0](LICENSE) — © 2026 Reflex Hardware Security.
- Scripts (`scripts/`): [MIT](LICENSE-CODE).
- The Reflex name and logo are not licensed: [TRADEMARKS.md](TRADEMARKS.md).
- No third-party logos or artwork are included; every shape is drawn from scratch by the scripts.

## 日本語

Reflex Hardware Security が描いた、ハードウェア・機器・セキュリティの立体（アイソメトリック）のイラスト集です。部品の絵と場面の絵、色の決まり（トークン）、絵を書き出すスクリプトをまとめています。

- **使ってよい範囲**: 商用も含めて、自由に使う・作り変える・配ることができます（CC BY 4.0）。
- **条件**: 絵の近くやクレジットの欄に、出典を書いてください。例:
  `イラスト: Reflex Design（Reflex Hardware Security, https://github.com/reflex-hs/reflex-design）CC BY 4.0`
  作り変えた場合は「改変あり」と書き添えてください。
- **会社名とロゴ**は商標で、このライセンスの対象外です（[TRADEMARKS.md](TRADEMARKS.md)）。Reflex が作った・推薦しているように見える使い方はしないでください。
- スクリプトは MIT ライセンスです。色や大きさの決まりは [docs/usage.md](docs/usage.md) にあります。
