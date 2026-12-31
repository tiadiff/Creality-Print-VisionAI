# Changelog

## 1.1.6 – 2027-01-01

- **Other sites can no longer use the local server.** In all the earlier versions, while the server was running, a page of any site open on the PC could get the picture of the camera, change the print speed or pause the print. Recent versions of Chrome and Edge ask for permission first, other browsers may not. Now the server answers only this PC and the panel in Creality Print.
- **The picture of the defect is back in the alarm.** It belongs to the script inside Creality Print: run the installer again to see it.

## 1.1.5 – 2026-12-31

- **The detection works with the upscaler off.** From version 1.1.1, in the GPU mode, every picture ended in an error unless the upscaler had been turned on first: no defect was seen and no print was paused.
- **On a PC with two graphics cards, the upscaler takes the faster one,** also when Windows is set to save power. If that card cannot run the model, it tries the first one of the PC and then the processor, and the log tells why.
- In the CPU mode, a false alarm can be ignored and the *CronoPrint* button opens the report. Both ended in an error.
- In the GPU mode, the *Server Manager* button opens its window also when only the AI server is running.

## 1.1.4 – 2026-12-31

- The release has one ZIP, with only what the add-on needs. The file `v1.1.3.zip` of the previous release was the console of CronoPrint by mistake.
- `Avvia_AI_Upscaler.bat` no longer shows an error about *Controller* when it starts. The rest of the program is the same.

## 1.1.3 – 2026-11-12

- The address of the printer is found by itself: from the environment variables, the settings of the supervisor, Creality Print or the [tray widget](https://github.com/tiadiff/creality-sparkx-widgety). It no longer waits for an old address when the printer changes IP.
- The panel in Creality Print, the services and the CronoPrint tools all use the address found.

## 1.1.2 – 2026-11-10

- Everything is off by default: the upscaler, the supervisor and the detection of defects start only when asked, so Creality Print opens without extra load.
- The installer and `upscale.js` no longer slow down Creality Print when the services are off.

## 1.1.1 – 2026-11-08

- Less load when idle: no drawing when the upscaler is off, slower polling, no duplicate connections to the printer.
- `uninstall_upscaler.ps1` restores the original page of Creality Print.
- A region of the picture can be watched on its own, and single defects can be ignored.
- Fewer false alarms from the reflections of the PEI plate.
- A button of the server manager next to *Sleep Mode*.

## 1.1.0 – 2026-11-08

- Upscaler and detection of defects work independently of each other.
- New panel in two columns.
- `server_manager.py` starts, stops and restarts the AI server from Creality Print.
- Detection of stringing and spaghetti, with confirmation time and automatic pause.
- Live telemetry of the nozzle: kind of line, speed and flow.

## 1.0.0 – 2026-11-07

- First version: Real-ESRGAN upscaling of the chamber camera on the graphics card, recovery of the shadows and fine control of the print speed inside Creality Print.
