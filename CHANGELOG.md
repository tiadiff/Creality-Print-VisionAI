# Changelog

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
