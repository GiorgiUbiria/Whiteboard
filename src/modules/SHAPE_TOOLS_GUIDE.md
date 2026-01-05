# Shape Tools Implementation Guide

**Assigned to:** Subrahmanya Manikanta Sugguna  
**Module:** `shape_tools.py`  
**Difficulty:** Beginner to Intermediate

## Overview

Your task is to implement **three shape drawing tools**: RectangleTool, CircleTool, and LineTool. These tools allow users to draw geometric shapes by clicking and dragging on the canvas.

## What You Need to Know

### 1. Understanding the Base Class

All three tools inherit from `BaseTool`, which provides:
- `self.canvas` - The canvas widget where drawing happens
- Three methods you need to implement: `on_click()`, `on_drag()`, `on_release()`

### 2. How Shape Tools Work

All three tools follow the same pattern:

1. **Click** (`on_click`): User clicks → Record start position → Create initial shape
2. **Drag** (`on_drag`): User drags → Update shape coordinates
3. **Release** (`on_release`): User releases → Reset for next shape

### 3. Creating Shapes

The canvas provides different methods for creating shapes:

- **Rectangle:** `canvas.create_rectangle(x1, y1, x2, y2, outline=color, fill=color, width=size)`
- **Circle/Oval:** `canvas.create_oval(x1, y1, x2, y2, outline=color, fill=color, width=size)`
- **Line:** `canvas.create_line(x1, y1, x2, y2, fill=color, width=size)`

### 4. Updating Shapes

To update a shape's position/size, use `canvas.coords()`:

```python
canvas.coords(item_id, x1, y1, x2, y2)
```

This updates the shape's bounding box coordinates.

### 5. Accessing Canvas Properties

The canvas provides:
- `self.canvas.current_color` - The outline/border color
- `self.canvas.fill_color` - The fill color (may be None)
- `self.canvas.brush_size` - The line thickness

### 6. Mouse Event Properties

The `event` object contains:
- `event.x` - X coordinate of mouse position
- `event.y` - Y coordinate of mouse position

## Implementation Strategy

**Start with one tool, then replicate the pattern!**

I recommend implementing them in this order:
1. **LineTool** (simplest - no fill)
2. **RectangleTool** (adds fill support)
3. **CircleTool** (same as rectangle, just different shape)

## Step-by-Step Implementation

### RectangleTool

#### Step 1: Initialize (`__init__`)

```python
def __init__(self, canvas):
    super().__init__(canvas)
    self.start_x = None
    self.start_y = None
    self.rect_id = None
```

**Why?** We need to track where the shape starts and the ID of the shape we're creating.

#### Step 2: Handle Click (`on_click`)

```python
def on_click(self, event):
    self.start_x = event.x
    self.start_y = event.y
    self.rect_id = self.canvas.create_rectangle(
        self.start_x, self.start_y,  # Top-left corner
        self.start_x, self.start_y,  # Bottom-right corner (same point initially)
        outline=self.canvas.current_color,
        fill=self.canvas.fill_color or '',
        width=self.canvas.brush_size
    )
```

**Why?**
- We record the starting position
- We create a rectangle starting at that point (initially a single pixel)
- We use the selected colors and brush size
- We store the rectangle ID so we can update it later

#### Step 3: Handle Drag (`on_drag`)

```python
def on_drag(self, event):
    if self.rect_id:
        self.canvas.coords(
            self.rect_id,
            self.start_x, self.start_y,  # Keep the start point
            event.x, event.y              # Update the end point
        )
```

**Why?**
- We check if we have a rectangle to update
- We update its coordinates from the start point to the current mouse position
- This creates the "stretching" effect as the user drags

#### Step 4: Handle Release (`on_release`)

```python
def on_release(self, event):
    self.rect_id = None
```

**Why?** We reset the rectangle ID so the next click starts a new rectangle.

### CircleTool

The CircleTool follows the exact same pattern as RectangleTool, but uses `create_oval()` instead:

```python
def on_click(self, event):
    self.start_x = event.x
    self.start_y = event.y
    self.circle_id = self.canvas.create_oval(
        self.start_x, self.start_y,
        self.start_x, self.start_y,
        outline=self.canvas.current_color,
        fill=self.canvas.fill_color or '',
        width=self.canvas.brush_size
    )
```

**Note:** `create_oval()` creates an oval that fits in the bounding rectangle defined by the coordinates.

### LineTool

The LineTool is similar but simpler (no fill):

```python
def on_click(self, event):
    self.start_x = event.x
    self.start_y = event.y
    self.line_id = self.canvas.create_line(
        self.start_x, self.start_y,
        self.start_x, self.start_y,
        fill=self.canvas.current_color,
        width=self.canvas.brush_size
    )
```

**Note:** Lines use `fill` for color (not `outline`), and don't have a fill option.

## Understanding Fill Color

The fill color can be `None` (no fill) or a color string. We handle this with:

```python
fill=self.canvas.fill_color or ''
```

This means:
- If `fill_color` is `None` → use `''` (empty string = transparent/no fill)
- If `fill_color` is a color → use that color

## Complete Example

Here's what the complete RectangleTool looks like:

```python
class RectangleTool(BaseTool):
    def __init__(self, canvas):
        super().__init__(canvas)
        self.start_x = None
        self.start_y = None
        self.rect_id = None
    
    def on_click(self, event):
        self.start_x = event.x
        self.start_y = event.y
        self.rect_id = self.canvas.create_rectangle(
            self.start_x, self.start_y,
            self.start_x, self.start_y,
            outline=self.canvas.current_color,
            fill=self.canvas.fill_color or '',
            width=self.canvas.brush_size
        )
    
    def on_drag(self, event):
        if self.rect_id:
            self.canvas.coords(
                self.rect_id,
                self.start_x, self.start_y,
                event.x, event.y
            )
    
    def on_release(self, event):
        self.rect_id = None
```

## Testing Your Implementation

1. **Run the application:**
   ```bash
   python src/main.py
   ```

2. **Test each tool:**
   - **Rectangle Tool:**
     - Select rectangle tool
     - Click and drag to draw rectangles
     - Try with and without fill (toggle "Fill Shapes" checkbox)
   - **Circle Tool:**
     - Select circle tool
     - Click and drag to draw circles/ovals
     - Try with and without fill
   - **Line Tool:**
     - Select line tool
     - Click and drag to draw straight lines
     - Lines don't have fill, only outline

3. **What to check:**
   - ✅ Shapes appear when you click and drag
   - ✅ Shapes stretch as you drag
   - ✅ Shapes use the selected color
   - ✅ Shapes use the selected brush size
   - ✅ Fill works when "Fill Shapes" is enabled
   - ✅ Each new click starts a new shape

## Common Issues and Solutions

### Issue: Nothing happens when I click and drag
**Solution:** Make sure you're creating the shape in `on_click()` and storing the item ID.

### Issue: Shape doesn't stretch as I drag
**Solution:** Make sure you're calling `canvas.coords()` in `on_drag()` to update the shape.

### Issue: Previous shape disappears when I start a new one
**Solution:** Make sure you're only resetting the ID in `on_release()`, not deleting the shape.

### Issue: Fill doesn't work
**Solution:** Make sure you're using `self.canvas.fill_color or ''` (not just `self.canvas.fill_color`).

### Issue: Wrong colors used
**Solution:** 
- For rectangles/circles: use `outline` for border, `fill` for interior
- For lines: use `fill` for the line color

### Issue: Shapes are too thin or too thick
**Solution:** Make sure you're using `self.canvas.brush_size` for the `width` parameter.

## Tips for Success

1. **Implement one tool at a time** - Start with LineTool (simplest), then RectangleTool, then CircleTool
2. **Test each tool** before moving to the next
3. **Copy and modify** - Once RectangleTool works, CircleTool is almost identical
4. **Use the same pattern** - All three tools follow the same structure

## Resources

### Python Tkinter Canvas Documentation
- [Tkinter Canvas create_rectangle](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/canvas.html#canvas.create_rectangle)
- [Tkinter Canvas create_oval](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/canvas.html#canvas.create_oval)
- [Tkinter Canvas create_line](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/canvas.html#canvas.create_line)
- [Tkinter Canvas coords](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/canvas.html#canvas.coords)
- [Tkinter Events](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/events.html)

### Learning Resources
- [Python Classes Tutorial](https://docs.python.org/3/tutorial/classes.html)
- [Tkinter Tutorial](https://realpython.com/python-gui-tkinter/)

## Need Help?

If you get stuck:
1. Review the `base_tool.py` file to understand the base class
2. Look at the pen tool implementation for similar patterns
3. Check the error messages in the terminal
4. Test your code step by step - implement one tool at a time
5. Once one tool works, the others follow the same pattern!

## Success Criteria

Your implementation is complete when:
- ✅ RectangleTool allows users to draw rectangles
- ✅ CircleTool allows users to draw circles/ovals
- ✅ LineTool allows users to draw straight lines
- ✅ All shapes use the selected color and brush size
- ✅ Fill works when enabled
- ✅ Shapes stretch correctly as user drags
- ✅ The application runs without errors
- ✅ All tools work with other features (undo/redo, save/load, etc.)

Good luck! 🎨✨
