# Repository map

Every top-level source module maps to a documentation page. Files not listed
individually are covered by the page for their directory or by the linked source.

| Source | Documentation page |
|---|---|
| `README.md`, `versions.json` | `overview/project.md` |
| `Boards.h`, `variants/`, `boards/` | `overview/hardware.md` |
| `RNode_Firmware.ino`, `Config.h`, `ResourceMonitor.cpp`, `ResourceMonitor.h` | `firmware/lifecycle.md` |
| `Config.h`, `FirewallMode.h` | `firmware/configuration.md` |
| `FirewallConfig.h` | `firmware/portal.md` |
| `sx126x.cpp`, `sx126x.h`, `sx127x.cpp`, `sx127x.h`, `sx128x.cpp`, `sx128x.h`, `RNode_Firmware.ino` | `firmware/lora.md` |
| `Power.h`, `Config.h` | `firmware/power.md` |
| `Display.h`, `Graphics.h`, `ST7789.h`, `Fonts/` | `firmware/display.md` |
| `FileSystem.cpp`, `FileSystem.h`, `FileSystemType.h`, `NoopFileSystem.h`, `FileStream.h` | `firmware/filesystem.md` |
| `Utilities.h`, `Framing.h`, `MD5.cpp`, `MD5.h`, `ResourceMonitor.cpp`, `ResourceMonitor.h`, `Input.h`, `CoordinateInput.h`, `Device.h`, `ROM.h`, `Modem.h` | `firmware/utilities.md` |
| `TcpInterface.h` | `firmware/interfaces/tcp.md` |
| `BleInterface.h`, `BleColumba.h`, `BlePrns.h`, `Bluetooth.h`, `BLESerial.cpp`, `BLESerial.h` | `firmware/interfaces/ble.md` |
| `EthernetUsb.h`, `EthernetUsbDriver.h`, `lib/CherryUSB` | `firmware/interfaces/ethernet.md` |
| `MdnsService.h`, `Remote.h`, `Advertise.h` | `firmware/interfaces/services.md` |
| `lib/microReticulum/src` | `reticulum/overview.md` |
| `lib/microReticulum/src/Transport.h`, `lib/microReticulum/src/Transport.cpp` | `reticulum/transport.md` |
| `lib/microReticulum/src/Destination.h`, `lib/microReticulum/src/Destination.cpp` | `reticulum/destination.md` |
| `lib/microReticulum/src/Packet.h`, `lib/microReticulum/src/Packet.cpp` | `reticulum/packet.md` |
| `lib/microReticulum/src/Link.h`, `lib/microReticulum/src/Link.cpp`, `lib/microReticulum/src/Resource.h`, `lib/microReticulum/src/Resource.cpp` | `reticulum/link-resource.md` |
| `lib/microReticulum/src/Interface.h`, `lib/microReticulum/src/Interface.cpp` | `reticulum/interfaces.md` |
| `lib/microReticulum/src/Identity.h`, `lib/microReticulum/src/Identity.cpp`, `lib/microReticulum/src/Cryptography`, `lib/microReticulum/src/Bytes.h` | `reticulum/identity-crypto.md` |
| `platformio.ini`, `extra_script.py`, `arduino-cli.yaml` | `build/platformio.md` |
| `boards/`, `variants/`, `Boards.h` | `build/boards.md` |
| `flash.py`, `docs/index.html`, `docs/manifest-v3.json`, `docs/manifest-v4-16mb.json`, `Release/esptool` | `build/flashing.md` |
| `Makefile`, `release_hashes.py`, `versions.json`, `docs/firmware/versions.json`, `docs/mirror_releases.py` | `build/releases.md` |
| `tools/rnprobe_rtnode.py`, `tools/rnode-probe/config`, `lib/microReticulum/src/Transport.cpp`, `RNode_Firmware.ino` | `diagnostics/rnprobe.md` |
| `Python Module/RNode.py`, `Python Module/Example.py` | `diagnostics/python-module.md` |
| `tests/`, `CONTRACT_TESTS.md`, `tests/PROOF_HARNESS.md` | `diagnostics/testing.md` |
| `tests/bench_*.py`, `tests/contract_agent.py`, `tests/prnsd/`, `tests/wan-backbone/` | `diagnostics/bench.md` |
| `PERFORMANCE_STRATEGY.md`, `ESP32_HEAP_FRAGMENTATION.md`, `ResourceMonitor.cpp`, `ResourceMonitor.h` | `diagnostics/performance.md` |
| `LEARNED_SO_FAR.md` | `reference/learned.md` |
| `CORE_PRINCIPLES.md` | `reference/core-principles.md` |
| `USB_ETHERNET_PLAN.md`, `EthernetUsb.h`, `EthernetUsbDriver.h` | `reference/usb-ethernet-plan.md` |
| `Documentation/RNode_v1_Manual.pdf`, `Documentation/README.md` | `reference/upstream-manual.md` |
| `LICENSE`, `licenses/`, `lib/microReticulum/LICENSE`, `lib/CherryUSB/LICENSE` | `reference/licenses.md` |
