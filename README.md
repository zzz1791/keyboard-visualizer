![Keyboard](kb.png)

# Keyboard Visualizer

A sleek, lightweight, and highly optimized virtual keyboard visualizer built using Python and CustomTkinter. It monitors global keyboard events and highlights active keys in real-time, making it perfect for streaming, screen recording, presentations, or accessibility purposes.

## Features

- **Real-time Key Tracking**: Captures keystrokes globally (even when the window is not focused) and instantly highlights them.
- **Ultra Smooth & Lightweight**: Employs key-state caching to only update widgets when their state changes, resulting in **~0% CPU usage** and zero stuttering.
- **Configurable Hold Duration**: Customizable key release delay (fade/hold out time) so highlights stay visible for a specified period after keys are released.
- **Draggable Window**: Borderless overlay that can be moved by clicking and dragging from any key.

## Project Structure

```text
keyboard/
│
├── main.py          # Application entry point
├── config.py        # Settings, colors, font, layout and key bindings
├── listener.py      # Background keyboard event listener daemon
└── keyboard_app.py  # CustomTkinter GUI layout & rendering logic
```

## Requirements

- Python 3.7+
- Windows (Note: the `keyboard` library requires root/administrator privileges on Linux/macOS)

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/zzz1791/keyboard-visualizer.git
   cd keyboard-visualizer
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```


## Usage

Run the visualizer using Python:
```bash
python main.py
```

## Configuration

You can customize the visualizer's appearance and behavior in `config.py`:

- **`KEY_RELEASE_DELAY`**: The duration (in seconds) that keys remain highlighted after being released.
- **`BG_COLOR` / `BTN_FG_COLOR` / `BTN_TEXT_COLOR` / `BTN_PRESSED_FG_COLOR`**: Fine-tune colors and themes.
- **`LAYOUT`**: Rearrange or add/remove keys on the layout grid.
- **`KEY_MAP`**: Customize how physical keyboard scan codes map to labels on the visual buttons.