# Pen Tool Implementation Guide

**Assigned to:** Fida Fathima Parveen  
**Module:** `pen_tool.py`  
**Difficulty:** Beginner-Friendly

## Overview

Your task is to implement the **Pen Tool** - a freehand drawing tool that allows users to draw smooth lines by clicking and dragging the mouse on the canvas.

## What You Need to Know

### 1. Understanding the Base Class

The `PenTool` class inherits from `BaseTool`, which provides:
- `self.canvas` - The canvas widget where drawing happens
- Three methods you need to implement: `on_click()`, `on_drag()`, `on_release()`

### 2. How the Pen Tool Works

The pen tool works in three stages:

1. **Click** (`on_click`): User clicks the mouse → Record the starting position
2. **Drag** (`on_drag`): User moves mouse while holding button → Draw lines continuously
3. **Release** (`on_release`): User releases button → Reset for next drawing

### 3. Drawing Lines

The canvas has a method `create_line()` that draws lines. Here's how to use it:

```python
self.canvas.create_line(
    x1, y1,        # Start point coordinates
    x2, y2,        # End point coordinates
    fill="black",  # Line color
    width=3,       # Line thickness
    capstyle=tk.ROUND,  # Rounded line ends
    smooth=tk.TRUE     # Smooth curves
)
```

### 4. Accessing Canvas Properties

The canvas provides these properties you can use:
- `self.canvas.current_color` - The currently selected color (e.g., "black", "red", "#FF0000")
- `self.canvas.brush_size` - The currently selected brush size (integer, e.g., 3, 5, 10)

### 5. Mouse Event Properties

The `event` object passed to your methods contains:
- `event.x` - X coordinate of mouse position
- `event.y` - Y coordinate of mouse position

## Step-by-Step Implementation

### Step 1: Initialize the Tool (`__init__`)

```python
def __init__(self, canvas):
    super().__init__(canvas)  # Call parent constructor
    self.last_x = None        # Track last X position
    self.last_y = None        # Track last Y position
```

**Why?** We need to remember where the mouse was last, so we can draw a line from there to the current position.

### Step 2: Handle Mouse Click (`on_click`)

```python
def on_click(self, event):
    self.last_x = event.x  # Remember where we started
    self.last_y = event.y
```

**Why?** When the user clicks, we record the starting point. This will be the beginning of our first line segment.

### Step 3: Handle Mouse Drag (`on_drag`)

This is the most important part! As the user drags, we draw many small line segments:

```python
def on_drag(self, event):
    if self.last_x is not None and self.last_y is not None:
        # Draw line from last position to current position
        self.canvas.create_line(
            self.last_x, self.last_y,  # From last position
            event.x, event.y,          # To current position
            fill=self.canvas.current_color,
            width=self.canvas.brush_size,
            capstyle=tk.ROUND,
            smooth=tk.TRUE
        )
        # Update last position for next segment
        self.last_x = event.x
        self.last_y = event.y
```

**Why?** 
- We check if we have a previous position (if not, this is the first drag after click)
- We draw a line from the last position to the current position
- We update the last position so the next drag continues from here
- This creates a smooth, continuous line as the user drags

### Step 4: Handle Mouse Release (`on_release`)

```python
def on_release(self, event):
    self.last_x = None
    self.last_y = None
```

**Why?** When the user releases the mouse, we reset the tracking. The next click will start a new drawing.

## Complete Example

Here's what the complete implementation looks like:

```python
class PenTool(BaseTool):
    def __init__(self, canvas):
        super().__init__(canvas)
        self.last_x = None
        self.last_y = None
    
    def on_click(self, event):
        self.last_x = event.x
        self.last_y = event.y
    
    def on_drag(self, event):
        if self.last_x is not None and self.last_y is not None:
            self.canvas.create_line(
                self.last_x, self.last_y,
                event.x, event.y,
                fill=self.canvas.current_color,
                width=self.canvas.brush_size,
                capstyle=tk.ROUND,
                smooth=tk.TRUE
            )
        self.last_x = event.x
        self.last_y = event.y
    
    def on_release(self, event):
        self.last_x = None
        self.last_y = None
```

## Testing Your Implementation

1. **Run the application:**
   ```bash
   python src/main.py
   ```

2. **Test the pen tool:**
   - Click on the canvas and drag your mouse
   - You should see a line being drawn
   - Try different colors and brush sizes from the toolbar
   - The line should be smooth and continuous

3. **What to check:**
   - ✅ Lines appear when you click and drag
   - ✅ Lines use the selected color
   - ✅ Lines use the selected brush size
   - ✅ Lines are smooth (not jagged)
   - ✅ Each new click starts a new line

## Common Issues and Solutions

### Issue: Nothing happens when I click and drag
**Solution:** Make sure you're calling `super().__init__(canvas)` in `__init__` and storing the click position in `on_click`.

### Issue: Lines are jagged or disconnected
**Solution:** Make sure you're updating `last_x` and `last_y` in `on_drag` after drawing each line segment.

### Issue: Lines don't use the selected color
**Solution:** Make sure you're using `self.canvas.current_color` (not a hardcoded color).

### Issue: Lines are too thin or too thick
**Solution:** Make sure you're using `self.canvas.brush_size` for the width parameter.

## Resources

### Python Tkinter Canvas Documentation
- [Tkinter Canvas create_line](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/canvas.html#canvas.create_line)
- [Tkinter Events](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/events.html)

### Learning Resources
- [Python Classes Tutorial](https://docs.python.org/3/tutorial/classes.html)
- [Tkinter Tutorial](https://realpython.com/python-gui-tkinter/)

## Need Help?

If you get stuck:
1. Review the `base_tool.py` file to understand the base class
2. Look at other tool implementations (like `shape_tools.py`) for reference
3. Check the error messages in the terminal - they often tell you what's wrong
4. Test your code step by step - implement one method at a time

## Success Criteria

Your implementation is complete when:
- ✅ Users can click and drag to draw freehand lines
- ✅ Lines use the selected color and brush size
- ✅ Lines are smooth and continuous
- ✅ The application runs without errors
- ✅ The pen tool works with all other features (undo/redo, save/load, etc.)

Good luck! 🎨
