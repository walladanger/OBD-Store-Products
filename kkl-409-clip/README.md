# KKL 409.1 USB OBD-II Diagnostic Cable (FTDI FT232RL)

## Overview
The KKL 409.1 is a USB-to-OBD-II K-line diagnostic interface built on a genuine-style FTDI FT232R USB serial chip. It is a passthrough cable: it converts USB to the K-line (ISO 9141-2 / KWP2000) signal, and the diagnostic software on the PC does all of the protocol work.

## Tested hardware details (verified on Windows 11, 2026-11-27)
| Item | Value |
|---|---|
| USB chip | FTDI FT232R |
| USB IDs | VID 0403, PID 6001 |
| Serial number | AM6KP9MU |
| Windows device | USB Serial Converter + USB Serial Port |
| Assigned port | COM3 |
| Driver | FTDI VCP (Windows built-in / FTDI CDM), status OK |
| Default latency timer | 16 ms (stock FTDI settings) |

Plug-in behavior: Windows detects the cable and installs the FTDI driver automatically. The first "Device ... was configured" event in Event Viewer shows a blank driver (Driver Name: null). That is normal: it is logged before the driver attaches. The device then appears as "USB Serial Port (COMx)" with status OK.

## Compatibility
**Works with:**
- VW / Audi / Seat / Skoda vehicles that use K-line diagnostics, roughly model years 1996 to about 2005 (some models to 2007).
- Generic K-line OBD-II (ISO 9141-2, ISO 14230 KWP2000) vehicles, with K-line software.
- Software: VCDS-Lite, VAG-COM 311 / 409.1-era releases, VAG KKL tools, and other K-line utilities.

**Does NOT work with:**
- ELM327 apps (Torque, OBD Auto Doctor, etc.). The cable does not answer ELM327 "AT" commands. A test sending `ATZ` and `ATI` at 38400 baud on COM3 returned no reply, which is expected for this cable.
- CAN-bus diagnostics. Most vehicles from about 2006 onward, including the 2014 VW CC, run diagnostics over CAN, so this cable reaches few or none of their modules. Use a HEX-CAN / VCDS interface, OBDeleven, or a CAN-capable ELM327 adapter for those cars.

## Setup
1. Plug the cable into a USB port and wait for Windows to install the FTDI driver.
2. Open Device Manager > Ports (COM & LPT) and note the COM number (for example COM3).
3. Open the port's Properties > Port Settings > Advanced, and set **Latency Timer to 1 ms**. Leave everything else at default. K-line timing is tight, and 16 ms can cause dropouts.
4. Keep the port in the range COM1 to COM4. Older VAG software only scans those ports.
5. Plug the OBD end into the car's diagnostic port and turn the **ignition ON** (engine off is fine).
6. In the software (for example VCDS-Lite), select the COM port and run its port test, then connect to a module.

## Troubleshooting
| Symptom | Cause / fix |
|---|---|
| App says "no response" or can't read the adapter | It is an ELM327 app. Use K-line software such as VCDS-Lite. |
| Port opens but no modules respond | The ignition is off, or the car uses CAN diagnostics (most cars from 2006 onward). |
| Intermittent dropouts | Set Latency Timer to 1 ms. Close other apps that might hold the COM port. |
| Software can't find the port | Move the port to COM1 to COM4 in Advanced settings. |
| Blank driver event in Event Viewer | Normal first event before the driver attaches. Check Device Manager instead. |

## In the box
- 1 x KKL 409.1 USB to OBD-II 16-pin cable (FTDI FT232R)

## Notes
This cable is best for older VAG and K-line vehicles. Buyers with newer CAN-bus cars should choose a CAN-capable interface.
