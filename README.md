# TUI Text Editor

A text editor that runs in the terminal, written in Python with [Textual](https://textual.textualize.io/).

The in-app text is in Portuguese.

## Features

- Open, edit and save text files
- Save a copy with another name or in another folder
- File name and unsaved changes (`*`) shown at the top
- Confirmation before losing unsaved changes or replacing a file
- Undo and redo
- Notifications for saved files and errors
- Works with keyboard and mouse

## Getting started

You need **Python 3.10** or later.

1. Clone the repository:

   ```bash
   git clone https://github.com/Joaopedro01dev/TUI-Text-Editor-with-Python-and-Textual.git
   cd TUI-Text-Editor-with-Python-and-Textual
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # Linux and macOS
   source venv/bin/activate
   ```

3. Install the dependencies and run the editor:

   ```bash
   pip install -r requirements.txt
   python editor.py
   ```

## Keyboard shortcuts

| Shortcut | Action |
|---|---|
| `Ctrl+O` | Open a file |
| `Ctrl+S` | Save |
| `Ctrl+D` | Save as |
| `Ctrl+L` | Clear the text |
| `Ctrl+Z` | Undo |
| `Ctrl+Y` | Redo |
| `Ctrl+Q` | Quit |
| `Esc` | Close a dialog |

When opening or saving, type the path of the file, such as `notes.txt` or `folder/notes.txt`, and press `Enter`. Paths are relative to the folder where you started the editor.

Files are read and saved in UTF-8.

## Project structure

```text
TUI-Text-Editor-with-Python-and-Textual/
├── editor.py          # Editor, dialogs and styles
├── requirements.txt
├── LICENSE
└── README.md
```

## License

Released under the MIT License. See [LICENSE](LICENSE) for details.
