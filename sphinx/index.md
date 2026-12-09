# RTNode documentation

RTNode turns a Heltec WiFi LoRa 32 V3/V4 into a Reticulum transport node. This
documentation is organised to mirror the repository: each section maps to the
firmware modules, the vendored Reticulum library, the build system and the
test/tooling directories.

Start with the repository map if you are looking for the page for a particular
source file or directory.

```{toctree}
:maxdepth: 2
:caption: Overview

overview/project
overview/repository-map
overview/hardware
```

```{toctree}
:maxdepth: 2
:caption: Firmware

firmware/lifecycle
firmware/configuration
firmware/portal
firmware/lora
firmware/power
firmware/display
firmware/filesystem
firmware/utilities
firmware/interfaces/tcp
firmware/interfaces/ble
firmware/interfaces/ethernet
firmware/interfaces/services
```

```{toctree}
:maxdepth: 2
:caption: Reticulum

reticulum/overview
reticulum/transport
reticulum/destination
reticulum/packet
reticulum/link-resource
reticulum/interfaces
reticulum/identity-crypto
```

```{toctree}
:maxdepth: 2
:caption: Build and release

build/platformio
build/boards
build/flashing
build/releases
```

```{toctree}
:maxdepth: 2
:caption: Diagnostics and tools

diagnostics/rnprobe
diagnostics/python-module
diagnostics/testing
diagnostics/bench
diagnostics/performance
```

```{toctree}
:maxdepth: 2
:caption: Reference

reference/learned
reference/core-principles
reference/usb-ethernet-plan
reference/upstream-manual
reference/licenses
```

```{toctree}
:maxdepth: 2
:caption: API

api/index
```
