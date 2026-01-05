# File Manager Implementation Guide

**Assigned to:** Wilna Wilson  
**Module:** `file_manager.py`  
**Difficulty:** Intermediate to Advanced

## Overview

Your task is to implement the **File Manager** - a system that enables saving, loading, and exporting whiteboard drawings. This involves JSON file I/O, file dialogs, and image export using PIL/Pillow.

## What You Need to Know

### 1. JSON File Format

JSON (JavaScript Object Notation) is a text format for storing data:

```python
import json

# Writing JSON
data = {'version': '1.0', 'items': [...]}
with open('file.wb', 'w') as f:
    json.dump(data, f, indent=2)

# Reading JSON
with open('file.wb', 'r') as f:
    data = json.load(f)
```

### 2. File Dialogs

Tkinter provides file dialogs for user interaction:

```python
from tkinter import filedialog

# Save dialog
filename = filedialog.asksaveasfilename(
    defaultextension=".wb",
    filetypes=[("Whiteboard Files", "*.wb"), ("All Files", "*.*")]
)

# Open dialog
filename = filedialog.askopenfilename(
    defaultextension=".wb",
    filetypes=[("Whiteboard Files", "*.wb"), ("All Files", "*.*")]
)
```

### 3. PIL/Pillow for Image Export

PIL (Python Imaging Library) / Pillow is used to create and save images:

```python
from PIL import Image, ImageDraw

# Create new image
image = Image.new("RGB", (width, height), "white")

# Create drawing context
draw = ImageDraw.Draw(image)

# Draw shapes
draw.line([(x1, y1), (x2, y2)], fill="black", width=2)
draw.rectangle([(x1, y1), (x2, y2)], outline="black", fill="red")
draw.ellipse([(x1, y1), (x2, y2)], outline="black", fill="blue")
draw.text((x, y), "Hello", fill="black")

# Save image
image.save("output.png", "PNG")
image.save("output.jpg", "JPEG")
```

### 4. Error Handling

Always use try/except for file operations:

```python
try:
    # File operation
    with open(filename, 'w') as f:
        f.write(data)
    messagebox.showinfo("Success", "File saved!")
except Exception as e:
    messagebox.showerror("Error", f"Failed: {str(e)}")
```

## Step-by-Step Implementation

### Step 1: Initialize (`__init__`)

```python
def __init__(self, canvas, root):
    self.canvas = canvas
    self.root = root
    self.current_file = None
```

**Why?**
- We store references to canvas and root window
- `current_file` tracks the currently open file (for "Save" vs "Save As")

### Step 2: Save File (`save_file`)

```python
def save_file(self, filename=None):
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

**Why?**
- If no filename, try to use current_file
- If still no filename, show "Save As" dialog
- We get all canvas items and save them as JSON
- We show success/error messages
- We update current_file after successful save

### Step 3: Save As File (`save_as_file`)

```python
def save_as_file(self):
    filename = filedialog.asksaveasfilename(
        defaultextension=".wb",
        filetypes=[("Whiteboard Files", "*.wb"), ("All Files", "*.*")]
    )
    if filename:
        self.save_file(filename)
```

**Why?** This shows a dialog to let the user choose where to save.

### Step 4: Load File (`load_file`)

```python
def load_file(self, filename=None):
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

**Why?**
- If no filename, show "Open" dialog
- We read JSON from file
- We restore items to canvas
- We update current_file and show success message

### Step 5: Export PNG (`export_png`)

```python
def export_png(self, filename=None):
    if not filename:
        filename = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Files", "*.png"), ("All Files", "*.*")]
        )
    if filename:
        self._export_image(filename, "PNG")
```

**Why?** Shows dialog and calls the core export method with "PNG" format.

### Step 6: Export JPG (`export_jpg`)

```python
def export_jpg(self, filename=None):
    if not filename:
        filename = filedialog.asksaveasfilename(
            defaultextension=".jpg",
            filetypes=[("JPG Files", "*.jpg"), ("All Files", "*.*")]
        )
    if filename:
        self._export_image(filename, "JPEG")
```

**Why?** Note: PIL uses "JPEG" (not "JPG") as the format name.

### Step 7: Safe Int Helper (`_safe_int`)

```python
def _safe_int(self, value):
    if value is None:
        return 2
    try:
        return int(float(str(value)))
    except (ValueError, TypeError):
        return 2
```

**Why?**
- Width values might come as strings like "3.0"
- We convert: string → float → int
- If conversion fails, return default (2)

### Step 8: Export Image (`_export_image`)

This is the most complex method. Here's the structure:

```python
def _export_image(self, filename, format):
    try:
        # Get canvas dimensions
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        if width <= 1 or height <= 1:
            width, height = 1000, 700
        
        # Create image
        image = Image.new("RGB", (width, height), "white")
        draw = ImageDraw.Draw(image)
        
        # Get items and draw them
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
                continue  # Skip items that fail to draw
        
        # Save image
        image.save(filename, format)
        messagebox.showinfo("Success", f"Image exported successfully to {filename}!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to export image: {str(e)}")
```

**Why?**
- We get canvas dimensions (with fallback if invalid)
- We create a white image
- We loop through all items and draw them
- We use try/except for each item (some might fail)
- We save the image and show success message

## Understanding PIL Drawing Methods

### Draw Line
```python
draw.line([(x1, y1), (x2, y2)], fill="black", width=2)
```

### Draw Rectangle
```python
draw.rectangle([(x1, y1), (x2, y2)], outline="black", fill="red", width=2)
```

### Draw Ellipse (Circle/Oval)
```python
draw.ellipse([(x1, y1), (x2, y2)], outline="black", fill="blue", width=2)
```

### Draw Text
```python
draw.text((x, y), "Hello", fill="black")
```

## Testing Your Implementation

1. **Run the application:**
   ```bash
   python src/main.py
   ```

2. **Test save/load:**
   - Draw something on canvas
   - File → Save As → save as "test.wb"
   - Clear canvas
   - File → Open → open "test.wb"
   - Your drawing should reappear

3. **Test export:**
   - Draw something on canvas
   - File → Export PNG → save as "test.png"
   - File → Export JPG → save as "test.jpg"
   - Open the image files - they should show your drawing

4. **What to check:**
   - ✅ Save creates .wb file
   - ✅ Load restores drawing from .wb file
   - ✅ Export PNG creates PNG image
   - ✅ Export JPG creates JPG image
   - ✅ Error messages appear for invalid files
   - ✅ Success messages appear for successful operations

## Common Issues and Solutions

### Issue: JSON file is empty or corrupted
**Solution:** Make sure you're using `json.dump()` correctly and closing the file properly (use `with` statement).

### Issue: Image export doesn't work
**Solution:** Make sure PIL/Pillow is installed: `pip install Pillow`. Check that you're using correct format names ("PNG", "JPEG").

### Issue: Width values cause errors
**Solution:** Use `_safe_int()` helper method to convert width values safely.

### Issue: Some items don't appear in exported image
**Solution:** Make sure you're checking `len(coords)` before drawing. Some items might have invalid coordinates.

### Issue: File dialog doesn't appear
**Solution:** Make sure you're calling `filedialog.asksaveasfilename()` or `filedialog.askopenfilename()` correctly.

## Resources

### Python Documentation
- [JSON Module](https://docs.python.org/3/library/json.html)
- [File I/O](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [Tkinter filedialog](https://docs.python.org/3/library/tkinter.filedialog.html)

### PIL/Pillow Documentation
- [PIL Image](https://pillow.readthedocs.io/en/stable/reference/Image.html)
- [PIL ImageDraw](https://pillow.readthedocs.io/en/stable/reference/ImageDraw.html)

### Learning Resources
- [JSON Tutorial](https://www.w3schools.com/python/python_json.asp)
- [File Handling in Python](https://realpython.com/read-write-files-python/)

## Need Help?

If you get stuck:
1. Review JSON file I/O examples
2. Test file dialogs separately
3. Test PIL image creation separately
4. Check error messages in terminal
5. Test with simple drawings first

## Success Criteria

Your implementation is complete when:
- ✅ Save creates .wb files with canvas data
- ✅ Load restores drawings from .wb files
- ✅ Export PNG creates PNG images
- ✅ Export JPG creates JPG images
- ✅ All file operations show appropriate messages
- ✅ Error handling works for invalid files
- ✅ The application runs without errors
- ✅ All file operations work with all drawing tools

Good luck! 💾✨
