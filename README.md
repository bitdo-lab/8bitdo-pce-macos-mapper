# 8BitDo PCE 2.4G macOS Mapper (`pce_mapper.py`)

A lightweight, zero-bloat Python script that reads raw USB HID reports from the **8BitDo PCE 2.4G dongle (`0f0d:0138`)** and injects native macOS keyboard events using Quartz (`kCGSessionEventTap`).

Built specifically to get the 8BitDo PCE 2.4G controller working reliably inside **Google Chrome / RomM (EmulatorJS)** on macOS without third-party mapper apps.

![Architecture Diagram](diagram.jpg)

## Why?
Browser Gamepad API detection on macOS often fails or drops inputs with 2.4G retro dongles like the 8BitDo PCE receiver. This script bypasses the browser Gamepad API entirely by polling the dongle directly via `hidapi` and sending clean virtual keystrokes to the active session.

## Default Key Mapping
| PC Engine Input | HID Report Byte / Mask | Mapped Key |
| :--- | :--- | :--- |
| D-Pad (Up / Down / Left / Right) | `report[2] & 0x0F` (Hat Switch) | Arrow Keys |
| Button I (Right) | `report[0] & 0x02` | `z` (or swap in RomM) |
| Button II (Left) | `report[0] & 0x04` | `x` (or swap in RomM) |
| SELECT | `report[1] & 0x01` | `v` |
| RUN | `report[1] & 0x02` | `Enter` |

*(If I and II feel reversed in-game, just click **Set** next to I and II in RomM's Control Settings and swap them.)*

## Setup

### Tested Environment
* **Hardware:** MacBook Air (13-inch, M4, 2025) — 16 GB RAM
* **OS:** macOS Golden Gate 27.3
* **Browser:** Google Chrome `160.0.8195.44` (arm64)
* **Emulator:** RomM `5.4.1` (EmulatorJS)


### 1. Install dependencies
```bash
pip3 install hidapi pyobjc-framework-Quartz
```

### 2. Grant macOS Permissions
* Add **Terminal** under **System Settings → Privacy & Security → Input Monitoring** (and **Accessibility** if prompted).
* Under **System & App Protection Override** for Google Chrome, set Terminal to **Always** so background keystrokes are injected smoothly without being blocked or prompting.

### 3. Run the mapper
```bash
python3 pce_mapper.py
```
Keep Terminal running in the background while you play.

*(Tip: add `alias pce="python3 ~/pce_mapper.py"` to `~/.zshrc` to launch it with just `pce`.)*

### 4. Configure RomM / EmulatorJS
In RomM's **Control Settings**:
* Leave the **Gamepad** column **blank**.
* Click **Set** under the **Keyboard** column and press each button on your 8BitDo PCE 2.4G controller while `pce_mapper.py` is running.

## License
MIT License — free to use, modify, and share.

