# Advanced Digital White Board

A modular whiteboard application built with Python and Tkinter. Features an optional plugin-based architecture where the application works with 0-8 independent modules.

## Features

- **Base Application**: Works standalone with just a canvas
- **Optional Modules**: 8 independent modules that auto-register if present
- **Module Registry**: Automatically discovers and loads available modules
- **Modular Design**: Each module is completely optional - remove any module and the app still works

## Modules

1. **Pen Tool** (`pen_tool.py`) - Freehand drawing
2. **Shape Tools** (`shape_tools.py`) - Rectangle, Circle, Line
3. **Eraser Tool** (`eraser_tool.py`) - Erasing functionality
4. **Text Tool** (`text_tool.py`) - Text input
5. **Toolbar UI** (`toolbar_ui.py`) - Tool selection, colors, brush size
6. **State Manager** (`state_manager.py`) - Undo/Redo functionality
7. **File Manager** (`file_manager.py`) - Save/Load/Export operations

## Quick Start

### Running from Source

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python src/main.py
```

### Building Executable

**Linux/Mac:**
```bash
chmod +x build_linux.sh
./build_linux.sh
```

**Windows:**
```cmd
build_windows.bat
```

The executable will be in `dist/Whiteboard` (Linux) or `dist/Whiteboard.exe` (Windows).

## Project Structure

```
project/
├── src/
│   ├── main.py              # Application entry point
│   ├── base_app.py          # Core application class
│   ├── base_canvas.py       # Base canvas widget
│   ├── module_registry.py   # Module discovery and loading
│   └── modules/             # Optional modules
│       ├── base_tool.py     # Base class for tools
│       ├── pen_tool.py      # Pen tool
│       ├── shape_tools.py   # Shape tools
│       ├── eraser_tool.py   # Eraser tool
│       ├── text_tool.py     # Text tool
│       ├── toolbar_ui.py    # Toolbar UI
│       ├── state_manager.py # State management
│       └── file_manager.py  # File operations
├── requirements.txt
├── build_linux.sh           # Linux build script
├── build_windows.bat        # Windows build script
└── README.md
```

## Git Workflow

- **main branch**: Complete working version with all modules implemented
- **member branches**: Individual module branches for team members to work on

See `GIT_SETUP_OPTIONAL.md` for detailed Git setup instructions.

## Architecture

The application uses a plugin-based architecture where:

- The base application (`BaseWhiteboardApp`) works independently
- Modules are discovered dynamically via `ModuleRegistry`
- Each module is optional - the app gracefully handles missing modules
- Modules register themselves with the application when loaded

## Requirements

- Python 3.7+
- tkinter (usually included with Python)
- Pillow (PIL) - for image export functionality

## License

This project is for educational purposes.
