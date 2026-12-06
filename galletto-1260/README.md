# EOBD2 Galletto 1260 USB ECU Flasher Cable (FTDI FT232R)

Full product sheet: [`SHEET.md`](SHEET.md)

## Overview
The Galletto 1260 is a USB-to-OBD-II K-line **ECU flashing (chip tuning) cable**. It is a clone of FG Technology's EOBD2 interface. It reads and writes engine control unit (ECU) flash memory through the car's diagnostic port, using the bundled "New Serial" (ECU Flasher) software. It is not a scan tool: it does not read fault codes or live data.

## Tested hardware details (verified on Windows 11, 2026-11-27)
| Item | Value |
|---|---|
| USB chip | FTDI FT232R |
| USB IDs | VID 0403, PID 6001 |
| USB device name (EEPROM) | EOBD2 |
| Serial number | 47514789 |
| Windows device | USB Serial Converter + USB Serial Port |
| Assigned port | COM4 |
| Driver | FTDI 2.12.36.20 (installed by Windows Update), status OK |
| ELM327 test | No reply to `ATZ` / `ATI` at 9600, 10400, 38400 and 115200 baud (expected) |

The "EOBD2" USB name is what the Galletto software looks for to recognize the cable.

## What it does
- Reads and writes ECU flash (for example 29F400 / 29F800 chips) over K-line, OBD pin 7.
- Some ECUs need **Boot mode** (a pin on the ECU board bridged to ground, done on the bench).
- No checksum correction, no immobilizer (EEPROM) reading, no fault codes or live data.

## Supported ECU families (from the published Galletto 1260 list)
- Bosch EDC15 (C2, C3, C4, C5, C6, C7, P, VM)
- Bosch EDC16 (C8, C9, C31, C34, C39, U1, U31), older software versions only
- Bosch ME7.x (ME7.1, ME7.1.1, ME7.5, ME7.2.x and ME7.3.x in Boot mode)
- Bosch M2.1, M5.2, ME2.1, ME744 / ME745
- Siemens MS41 / MS42 / MS43, MSS50 / 52 / 53 / 54, SID 801 / 804 / 806 / 881, Sirius 32 / 34
- Marelli IAW 48P2, 49F, 4AF, 59F, 5NF
- Delphi DDCR

Typical vehicles: VW / Audi / Seat / Skoda 1.9 TDI PD and 1.8T (roughly 1998 to 2007), BMW E36 / E46 / E39 / E53, PSA HDi, Fiat / Alfa JTD, and similar.

## Does NOT work with
- **CAN-only, protected ECUs** such as Bosch MED17 / EDC17 and Simos 8+. That includes the 2014 VW CC and most cars from about 2008 onward.
- ELM327 apps (Torque, OBD Auto Doctor, etc.).
- General diagnostics (fault codes, coding, adaptations). Use VCDS, OBDeleven or a scan tool for those.

## Setup
1. Plug in the cable and let Windows install the FTDI driver.
2. In Device Manager, check the port (for example COM4). Keep it **below COM10**. Change it under Port Settings > Advanced if needed.
3. If the software won't detect the cable, roll the driver back to the older FTDI driver supplied with the cable (the "FTDI FT8U2XX Device" driver), and stop Windows from updating it.
4. Install and run the "New Serial" / ECU Flasher software, then select your ECU type.
5. Connect a **battery charger or stable power supply** to the car, then turn the ignition on.
6. **Always read and save the original file before writing anything.**

## Troubleshooting
| Symptom | Cause / fix |
|---|---|
| Software says the interface isn't found | Driver mismatch. Roll back to the cable's original FTDI driver. Check the port is below COM10. |
| No communication with the ECU | ECU not supported, ignition off, or Boot mode needed. |
| Read finishes with a checksum error, or the file is full of 0xFF | Counterfeit FTDI chip dropping bytes, or unstable voltage. Use a charger and a short USB cable, and retry. |
| Car won't start after a write | Restore the original file. Galletto doesn't correct checksums, so the file must already be checksum-correct. |

## Safety
ECU flashing can disable a vehicle if interrupted or if a wrong file is written. Keep the battery voltage stable, don't let the PC sleep, and keep a backup of the original read.

## In the box
- 1 x EOBD2 Galletto 1260 USB to OBD-II 16-pin cable (FTDI FT232R)
- Software CD (New Serial / ECU Flasher), if included by the seller
