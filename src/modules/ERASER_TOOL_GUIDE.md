# Eraser Tool Implementation Guide

**Assigned to:** Musammil Cherandavida  
**Module:** `eraser_tool.py`  
**Difficulty:** Beginner to Intermediate

## Overview

Your task is to implement the **Eraser Tool** - a tool that allows users to erase parts of their drawings by clicking and dragging the mouse over the canvas.

## What You Need to Know

### 1. Understanding the Base Class

The `EraserTool` class inherits from `BaseTool`, which provides:
- `self.canvas` - The canvas widget where drawing happens
- Three methods you need to implement: `on_click()`, `on_drag()`, `on_release()`

### 2. How the Eraser Tool Works

The eraser tool works in three stages:

1. **Click** (`on_click`): User clicks the mouse → Erase items at click point, record position
2. **Drag** (`on_drag`): User moves mouse while holding button → Erase items along the path
3. **Release** (`on_release`): User releases button → Reset for next erasing

### 3. Finding Items to Erase

The canvas has a method `find_overlapping()` that finds all items in a rectangular area:

```python
items = self.canvas.find_overlapping(x1, y1, x2, y2)
# Returns a tuple of item IDs that overlap with the rectangle
```

### 4. Deleting Items

To delete an item from the canvas:

```python
self.canvas.delete(item_id)  # Deletes a single item
```

### 5. Accessing Canvas Properties

The canvas provides:
- `self.canvas.brush_size` - The currently selected brush size (determines eraser size)

### 6. Mouse Event Properties

The `event` object contains:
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

**Why?** We need to remember where the mouse was last, so we can erase along the path from there to the current position.

### Step 2: Handle Mouse Click (`on_click`)

```python
def on_click(self, event):
    self.last_x = event.x  # Remember where we started
    self.last_y = event.y
    self._erase_at(event.x, event.y)  # Erase at click point
```

**Why?** When the user clicks, we immediately erase items at that point and record the starting position.

### Step 3: Erase at a Point (`_erase_at`)

This is a helper method that erases all items in a square area:

```python
def _erase_at(self, x, y):
    # Find items in a square area around (x, y)
    size = self.canvas.brush_size
    items = self.canvas.find_overlapping(
        x - size, y - size,  # Top-left corner
        x + size, y + size   # Bottom-right corner
    )
    # Delete each item
    for item in items:
        self.canvas.delete(item)
```

**Why?** 
- We create a square area centered at (x, y)
- The size of the square is determined by `brush_size`
- We find all items that overlap with this area
- We delete each overlapping item

### Step 4: Handle Mouse Drag (`on_drag`)

```python
def on_drag(self, event):
    if self.last_x is not None and self.last_y is not None:
        # Erase along the path from last position to current position
        self._erase_along_path(self.last_x, self.last_y, event.x, event.y)
    # Update last position for next segment
    self.last_x = event.x
    self.last_y = event.y
```

**Why?** 
- We check if we have a previous position
- We erase along the path from last position to current position
- We update the last position for the next drag event

### Step 5: Erase Along a Path (`_erase_along_path`)

This is the trickiest part! We need to erase at multiple points along a line:

```python
def _erase_along_path(self, x1, y1, x2, y2):
    # Calculate how many steps we need
    steps = max(abs(x2 - x1), abs(y2 - y1))
    
    if steps > 0:
        # Loop through intermediate points
        for i in range(steps + 1):
            # Calculate position along the path (0.0 to 1.0)
            t = i / steps
            # Linear interpolation: calculate point between (x1,y1) and (x2,y2)
            x = int(x1 + t * (x2 - x1))
            y = int(y1 + t * (y2 - y1))
            # Erase at this point
            self._erase_at(x, y)
```

**Why?**
- We calculate the number of steps based on the distance
- For each step, we calculate a point along the line using linear interpolation
- We erase at each point, creating a continuous erasing effect
- Linear interpolation: `point = start + t * (end - start)` where t goes from 0.0 to 1.0

### Step 6: Handle Mouse Release (`on_release`)

```python
def on_release(self, event):
    self.last_x = None
    self.last_y = None
```

**Why?** When the user releases the mouse, we reset the tracking. The next click will start a new erasing sequence.

## Complete Example

Here's what the complete implementation looks like:

```python
class EraserTool(BaseTool):
    def __init__(self, canvas):
        super().__init__(canvas)
        self.last_x = None
        self.last_y = None
    
    def on_click(self, event):
        self.last_x = event.x
        self.last_y = event.y
        self._erase_at(event.x, event.y)
    
    def on_drag(self, event):
        if self.last_x is not None and self.last_y is not None:
            self._erase_along_path(self.last_x, self.last_y, event.x, event.y)
        self.last_x = event.x
        self.last_y = event.y
    
    def _erase_at(self, x, y):
        size = self.canvas.brush_size
        items = self.canvas.find_overlapping(
            x - size, y - size,
            x + size, y + size
        )
        for item in items:
            self.canvas.delete(item)
    
    def _erase_along_path(self, x1, y1, x2, y2):
        steps = max(abs(x2 - x1), abs(y2 - y1))
        if steps > 0:
            for i in range(steps + 1):
                t = i / steps
                x = int(x1 + t * (x2 - x1))
                y = int(y1 + t * (y2 - y1))
                self._erase_at(x, y)
    
    def on_release(self, event):
        self.last_x = None
        self.last_y = None
```

## Understanding Linear Interpolation

Linear interpolation is a way to calculate points between two endpoints:

```
Point A (x1, y1)  ----t=0.0----  ----t=0.5----  ----t=1.0----  Point B (x2, y2)
                         ↑              ↑              ↑
                    Start point    Middle point    End point
```

Formula: `point = start + t * (end - start)`

- When t = 0.0: point = start
- When t = 0.5: point = middle
- When t = 1.0: point = end

## Testing Your Implementation

1. **Run the application:**
   ```bash
   python src/main.py
   ```

2. **Test the eraser tool:**
   - First, draw something using the pen tool or shape tools
   - Select the eraser tool from the toolbar
   - Click and drag over the drawing
   - Items should be erased as you drag
   - Try different brush sizes - larger sizes should erase more

3. **What to check:**
   - ✅ Items are erased when you click
   - ✅ Items are erased continuously as you drag
   - ✅ Eraser size changes with brush size setting
   - ✅ Erasing works on lines, shapes, and text
   - ✅ Each new click starts a new erasing sequence

## Common Issues and Solutions

### Issue: Nothing happens when I click
**Solution:** Make sure you're calling `_erase_at()` in `on_click()` and that `find_overlapping()` is finding items.

### Issue: Erasing is choppy or has gaps
**Solution:** Make sure `_erase_along_path()` is calculating enough intermediate points. The number of steps should be based on the distance.

### Issue: Eraser is too small or too large
**Solution:** Make sure you're using `self.canvas.brush_size` correctly in `_erase_at()`.

### Issue: Some items aren't being erased
**Solution:** Check that your `find_overlapping()` rectangle is large enough. It should be `(x-size, y-size, x+size, y+size)`.

### Issue: Erasing is too slow
**Solution:** The number of steps in `_erase_along_path()` might be too high. You can optimize by using fewer steps for longer distances.

## Resources

### Python Tkinter Canvas Documentation
- [Tkinter Canvas find_overlapping](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/canvas.html#canvas.find_overlapping)
- [Tkinter Canvas delete](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/canvas.html#canvas.delete)
- [Tkinter Events](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/events.html)

### Learning Resources
- [Python Classes Tutorial](https://docs.python.org/3/tutorial/classes.html)
- [Linear Interpolation Explained](https://en.wikipedia.org/wiki/Linear_interpolation)
- [Tkinter Tutorial](https://realpython.com/python-gui-tkinter/)

## Need Help?

If you get stuck:
1. Review the `base_tool.py` file to understand the base class
2. Look at the pen tool implementation for similar patterns
3. Check the error messages in the terminal
4. Test your code step by step - implement one method at a time
5. Draw something first, then test erasing - you need items on the canvas to erase!

## Success Criteria

Your implementation is complete when:
- ✅ Users can click to erase items at a point
- ✅ Users can drag to erase items along a path
- ✅ Eraser size changes with brush size setting
- ✅ Erasing works on all types of items (lines, shapes, text)
- ✅ The application runs without errors
- ✅ The eraser tool works with all other features (undo/redo, save/load, etc.)

Good luck! 🧹✨
