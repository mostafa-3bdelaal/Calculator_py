# Calculator in Python (Tkinter)

A desktop calculator in about 60 lines: a display, a 4x4 button grid, and colour-coded keys. Standard library only.

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-3776AB)

## What it does

- A fixed 340x320 window with a right-aligned entry as the display.
- Sixteen buttons in a grid: digits, `+ - * /`, `C` to clear, `=` to evaluate.
- Colour coding by role: light blue for digits, blue for operators, orange for clear, red for equals. The keyboard mapping is legible before you read the labels.
- `=` evaluates the expression and replaces the display with the result.
- Any evaluation error (divide by zero, a half-typed expression) is caught and shown as `Math Error` instead of crashing the window.

## The two details worth noting

**The lambda capture.** Every button is created in a loop, so `command=lambda: click(char)` would pass the last value of `char` to all sixteen buttons. The fix is `lambda val=char: click(val)`, which binds the value at creation time. This is the classic Tkinter loop bug, and it is handled here.

**One `click` function for every button.** Rather than a handler per key, the button's own label is the argument, and `click` branches on it: `=` evaluates, `C` clears, anything else appends. Adding a key means adding it to the grid list.

## Run it

```bash
git clone https://github.com/mostafa-3bdelaal/Calculator_py.git
cd "Calculator_py/Calculator_py"
python Calculator_py.py
```

Tkinter ships with Python on Windows and macOS. On Linux, install it first: `sudo apt install python3-tk`.

## Limitations

- `eval` on the entry text. Fine for a local calculator with your own input; it is not something to feed untrusted strings.
- No keyboard bindings, so you have to click. No parentheses, no decimals, no backspace.
- No history, no memory keys, and the window cannot be resized (deliberate, to keep the grid fixed).

## Author

Mostafa Ahmed, AI engineer.
