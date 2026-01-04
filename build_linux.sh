#!/bin/bash
# Simple build script for Linux

cd "$(dirname "$0")"

echo "Building executable..."
pyinstaller --onefile \
    --paths=src \
    --add-data "src:src" \
    --hidden-import=tkinter \
    --hidden-import=tkinter.messagebox \
    --hidden-import=PIL \
    --hidden-import=PIL.Image \
    --hidden-import=PIL.ImageDraw \
    --hidden-import=base_app \
    --hidden-import=base_canvas \
    --hidden-import=module_registry \
    --hidden-import=modules \
    --hidden-import=modules.base_tool \
    --hidden-import=modules.pen_tool \
    --hidden-import=modules.shape_tools \
    --hidden-import=modules.eraser_tool \
    --hidden-import=modules.text_tool \
    --hidden-import=modules.toolbar_ui \
    --hidden-import=modules.state_manager \
    --hidden-import=modules.file_manager \
    src/main.py

if [ -f "dist/main" ]; then
    mv dist/main dist/Whiteboard
    chmod +x dist/Whiteboard
    echo "✓ Build successful!"
    echo "Executable: dist/Whiteboard"
    echo "Run with: ./dist/Whiteboard"
else
    echo "✗ Build failed"
    exit 1
fi
