# Creality Vision AI: spaghetti detection and a sharper camera for Creality Print

[![Latest release](https://img.shields.io/github/v/release/tiadiff/Creality-Print-VisionAI)](https://github.com/tiadiff/Creality-Print-VisionAI/releases/latest)
![Creality Print 7.3](https://img.shields.io/badge/Creality%20Print-7.3-00D284)
![Windows 10 and 11](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6)
[![MIT license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

<img src="docs/images/creality-print-ai-panel.png" width="230" align="right" alt="Panel of Creality Vision AI inside Creality Print: frame rates, shadows, sharpness, input and output resolution">

An add-on for **Creality Print 7.3** on Windows. It watches the camera of the printer and **pauses the print when it sees stringing or spaghetti**, makes the picture larger and clearer with AI, and shows what the nozzle is doing at every moment.

Everything runs on your PC, inside the window of Creality Print that you already use. Nothing is sent to a cloud, and there is no subscription.

It was made on a **Creality SparkX i7** and is meant for the **K1** and **K1 Max** too.

[Install it](#install) · [How to use it](#how-to-use-it) · [Good to know](#good-to-know) · [Remove it](#remove-it) · [Technical reference](docs/technical-reference.md) · [Changes](CHANGELOG.md)

## Features

- **Stringing and spaghetti detection.** A defect must stay visible for some seconds before the alarm. You choose how sensitive it is, and mark the false alarms so that they are ignored.
- **Automatic pause,** if you want it, so that a failed print does not waste a whole spool.
- **Real-time upscaling** of the camera to 1080p or 1440p with Real-ESRGAN, on any DirectX 12 graphics card: NVIDIA, AMD or Intel.
- **Shadows and sharpness.** Black filament on a dark plate becomes readable.
- **Live telemetry.** Outer wall, infill, supports or travel, with the real speed of the nozzle and the flow in mm³/s.
- **Fine speed control** from the same page.
- **Off until you turn it on.** The upscaler and the detection are independent, and neither of them starts by itself.

## Install

You need Windows 10 or 11, Creality Print 7.3 in its default folder, and [Python 3.12 or later](https://www.python.org/downloads/windows/) (64-bit). The upscaler also needs a DirectX 12 graphics card.

1. Download the ZIP from the [latest release](https://github.com/tiadiff/Creality-Print-VisionAI/releases/latest) and extract it to a folder that you will keep, or clone this repository. Open PowerShell in that folder and get the libraries:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\pip install -r requirements.txt
   ```

2. Close Creality Print. Open PowerShell **as administrator** in the same folder and run the installer:

   ```powershell
   powershell -ExecutionPolicy Bypass -File .\install_upscaler.ps1
   ```

   It keeps a copy of the original page of Creality Print, then adds one script to it.

The AI model is already in the ZIP and in the repository.

## How to use it

1. Start `Avvia_AI_Upscaler.bat`.
2. Open Creality Print and go to the page of the printer.
3. Click the **AI** badge in the corner of the camera. From there you turn the upscaler and the detection on and off, adjust the picture, and start or stop the server.

The panel is in Italian.

## Good to know

- **It can be wrong.** The detection lowers the risk, it does not replace a look at the printer from time to time.
- The upscaler makes the picture clearer, but it cannot show details that the camera has not seen.
- **After an update of Creality Print** the add-on may disappear. Run the installer again.
- On a GeForce RTX 4070, a 640 × 360 picture becomes 1080p in about 17 ms and takes 580 MB of video memory. On a slower card, choose a smaller input. If the PC has two graphics cards, the upscaler takes the faster one, also when Windows is set to save power.
- The `CronoPrint` folder has an early copy of the print history. The current version is [a project of its own](https://github.com/tiadiff/Creality-SparkX-CronoPrint).

## Remove it

As administrator:

```powershell
powershell -ExecutionPolicy Bypass -File .\uninstall_upscaler.ps1
```

The original page of Creality Print comes back.

## How it works

`upscale.js` runs inside the device page of Creality Print and sends the frames of the camera to a local server in Python. The server enlarges them with DirectML, looks for thin loose filaments with OpenCV, reads the state of the printer from Moonraker, and sends everything back to the page. The server only listens on your own PC, and it does not answer the web pages that you visit.

![Diagram of Creality Vision AI: the script in Creality Print, the local server with the AI model, and the printer](docs/images/architecture-pipeline.png)

The [technical reference](docs/technical-reference.md) covers the camera, the AI pipeline, the protocols and the detection algorithm.

## Contributing

False alarms and missed defects are the most useful reports. [Open an issue](https://github.com/tiadiff/Creality-Print-VisionAI/issues) with a picture of the camera, the material and the sensitivity.

## More for the Creality SparkX i7

[**Awesome SparkX i7**](https://github.com/tiadiff/awesome-sparkx-i7) collects the tools, models and guides that everybody has made for this printer. These are mine:

| Project | What it is for |
| :--- | :--- |
| [CronoPrint](https://github.com/tiadiff/Creality-SparkX-CronoPrint) | Print history, costs, filament spools, statistics and maintenance |
| [Tray widget](https://github.com/tiadiff/creality-sparkx-widgety) | The state of the print next to the Windows clock |
| [Melody Studio](https://github.com/tiadiff/Creality-PrintMelody) | Your own start, end and alert sounds |
| [Pen Plotter Studio](https://github.com/tiadiff/Creality-SparkX-PenPlotter) | Drawings on paper, with a pen beside the nozzle |
| [Creality Print optimizer](https://github.com/tiadiff/Creality-SparkX-Optimizer) | Fixes for slow startup, freezes and crashes of Creality Print 7.3 |
| [CAD and STL models](https://github.com/tiadiff/SPARKX-i7-CFS-Nano-CAD-Files) | The printer with and without CFS Nano, for FreeCAD and Blender |

## License

[MIT](LICENSE). Creality, Creality Print, K1, K1 Max and SparkX i7 are trademarks of Shenzhen Creality 3D Technology Co., Ltd. This project is not affiliated with Creality.
