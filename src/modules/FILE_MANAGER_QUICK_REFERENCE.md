# File Manager - Quick Reference Card

## Your Task
Implement the `FileManager` class in `file_manager.py` to enable save, load, and export operations.

## File to Edit
- `src/modules/file_manager.py` - **ONLY EDIT THIS FILE**

## Key Imports

```python
import tkinter as tk
from tkinter import filedialog, messagebox
import json
from PIL import Image, ImageDraw
import os
```

## Methods to Implement

### 1. `__init__(self, canvas, root)`
```python
self.canvas = canvas
self.root = root
self.current_file = None
```

### 2. `save_file(self, filename=None)`
```python
if not filename:
    filename = self.current_file
if not filename:
    self.save_as_file()
    return

try:
    items = self.canvas.get_all_items()
    data = {'version': '1.0', 'items': items}
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)
    messagebox.showinfo("Success", "File saved successfully!")
    self.current_file = filename
except Exception as e:
    messagebox.showerror("Error", f"Failed to save file: {str(e)}")
```

### 3. `save_as_file(self)`
```python
filename = filedialog.asksaveasfilename(
    defaultextension=".wb",
    filetypes=[("Whiteboard Files", "*.wb"), ("All Files", "*.*")]
)
if filename:
    self.save_file(filename)
```

### 4. `load_file(self, filename=None)`
```python
if not filename:
    filename = filedialog.askopenfilename(
        defaultextension=".wb",
        filetypes=[("Whiteboard Files", "*.wb"), ("All Files", "*.*")]
    )

if filename:
    try:
        with open(filename, 'r') as f:
            data = json.load(f)
        self.canvas.restore_items(data.get('items', []))
        self.current_file = filename
        messagebox.showinfo("Success", "File opened successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to open file: {str(e)}")
```

### 5. `export_png(self, filename=None)`
```python
if not filename:
    filename = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Files", "*.png"), ("All Files", "*.*")]
    )
if filename:
    self._export_image(filename, "PNG")
```

### 6. `export_jpg(self, filename=None)`
```python
if not filename:
    filename = filedialog.asksaveasfilename(
        defaultextension=".jpg",
        filetypes=[("JPG Files", "*.jpg"), ("All Files", "*.*")]
    )
if filename:
    self._export_image(filename, "JPEG")  # Note: "JPEG" not "JPG"
```

### 7. `_safe_int(self, value)`
```python
if value is None:
    return 2
try:
    return int(float(str(value)))
except (ValueError, TypeError):
    return 2
```

### 8. `_export_image(self, filename, format)`
```python
try:
    width = self.canvas.winfo_width()
    height = self.canvas.winfo_height()
    if width <= 1 or height <= 1:
        width, height = 1000, 700
    
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    
    items = self.canvas.get_all_items()
    for item_data in items:
        item_type = item_data['type']
        coords = item_data['coords']
        config = item_data.get('config', {})
        
        try:
            if item_type == 'line' and len(coords) >= 4:
                width_val = self._safe_int(config.get('width', 2))
                draw.line([(coords[0], coords[1]), (coords[2], coords[3])],
                         fill=config.get('fill', 'black'), width=width_val)
            elif item_type == 'rectangle' and len(coords) >= 4:
                width_val = self._safe_int(config.get('width', 2))
                draw.rectangle([(coords[0], coords[1]), (coords[2], coords[3])],
                             outline=config.get('outline', 'black'),
                             fill=config.get('fill', None), width=width_val)
            elif item_type == 'oval' and len(coords) >= 4:
                width_val = self._safe_int(config.get('width', 2))
                draw.ellipse([(coords[0], coords[1]), (coords[2], coords[3])],
                           outline=config.get('outline', 'black'),
                           fill=config.get('fill', None), width=width_val)
            elif item_type == 'text' and len(coords) >= 2:
                draw.text((coords[0], coords[1]), config.get('text', ''),
                         fill=config.get('fill', 'black'))
        except Exception:
            continue
    
    image.save(filename, format)
    messagebox.showinfo("Success", f"Image exported successfully to {filename}!")
except Exception as e:
    messagebox.showerror("Error", f"Failed to export image: {str(e)}")
```

## Key Concepts

### JSON Operations
- `json.dump(data, file, indent=2)` - Write JSON to file
- `json.load(file)` - Read JSON from file

### File Dialogs
- `filedialog.asksaveasfilename()` - Save dialog
- `filedialog.askopenfilename()` - Open dialog

### PIL Image Operations
- `Image.new("RGB", (w, h), "white")` - Create new image
- `ImageDraw.Draw(image)` - Create draw context
- `draw.line()`, `draw.rectangle()`, `draw.ellipse()`, `draw.text()` - Draw shapes
- `image.save(filename, format)` - Save image

## Canvas Methods

- `canvas.get_all_items()` - Get all items
- `canvas.restore_items(items)` - Restore items
- `canvas.winfo_width()` - Get canvas width
- `canvas.winfo_height()` - Get canvas height

## Testing

```bash
python src/main.py
```

1. Draw something
2. File → Save As → save as "test.wb"
3. Clear canvas
4. File → Open → open "test.wb"
5. File → Export PNG → save as "test.png"
6. File → Export JPG → save as "test.jpg"

## Common Mistakes

❌ Using "JPG" instead of "JPEG" for PIL format  
❌ Not using try/except for file operations  
❌ Not checking if filename is empty  
❌ Not using _safe_int() for width values  
❌ Not checking coords length before drawing

## Full Guide
See `FILE_MANAGER_GUIDE.md` for detailed explanations and troubleshooting.
