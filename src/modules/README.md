# Optional Modules

This directory contains 8 independent modules that can be optionally loaded by the application.

## Module Overview

Each module is completely independent and optional. The application will work even if some modules are missing or not implemented.

### Core Module

- **`base_tool.py`** - Base class for all drawing tools. Required by tool modules.

### Drawing Tools

- **`pen_tool.py`** - PenTool class for freehand drawing
- **`shape_tools.py`** - RectangleTool, CircleTool, LineTool classes
- **`eraser_tool.py`** - EraserTool class for erasing
- **`text_tool.py`** - TextTool class for text input

### UI and Utilities

- **`toolbar_ui.py`** - Toolbar class with tool selection, color picker, and brush size controls
- **`state_manager.py`** - StateManager class for undo/redo functionality
- **`file_manager.py`** - FileManager class for save, load, and export operations

## Module Registration

Modules are automatically discovered and registered by `ModuleRegistry` in `src/module_registry.py`. Each module must:

1. Be in this `modules/` directory
2. Define a class with the expected name (e.g., `PenTool`, `Toolbar`, etc.)
3. Follow the interface defined by the base classes

## Implementation Details

- **Tools** inherit from `BaseTool` and implement drawing methods
- **Toolbar** provides UI controls and communicates with the canvas
- **StateManager** tracks canvas state for undo/redo
- **FileManager** handles file I/O operations

## Adding a New Module

1. Create a new Python file in this directory
2. Implement the required class
3. Add the module to the discovery list in `module_registry.py`
4. The module will be automatically loaded if present

## Module Dependencies

- Tool modules depend on `base_tool.py`
- All modules can use `tkinter` and standard library
- `file_manager.py` uses `PIL` for image export
