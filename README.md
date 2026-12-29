# FRANCEW CLIENT

A Windows desktop companion UI for BlueStacks 5 / Standoff 2.

> This project is a standalone interface and visual demo. It does not read or modify Standoff 2, inject into BlueStacks, automate aiming/firing, reveal players, or interact with the game process.

## Features
- Dark red/black desktop UI with AIM, TRIGGER, VISUALS, MISC and CONFIG tabs.
- Interactive local settings (FOV, smoothing, keybind labels, overlay appearance).
- Visual preview canvas showing a synthetic practice scene only.
- Save/load settings in `%APPDATA%/FRANCEW-CLIENT/config.json`.
- Windows EXE build through GitHub Actions.

## Build locally
Requires Python 3.11+ and Windows:
```powershell
py -m pip install -r requirements.txt
py -m PyInstaller --noconfirm --clean --onefile --windowed --name FRANCEW-CLIENT app.py
```
Output: `dist/FRANCEW-CLIENT.exe`.

## Build on GitHub
Open **Actions → Build Windows EXE → Run workflow**. After it finishes, download the `FRANCEW-CLIENT-windows` artifact from the workflow run.

## Disclaimer
For UI customization and harmless visual demonstrations only. No game-memory access, process injection, anti-cheat bypass, aimbot, triggerbot, or wallhack functionality is included.
