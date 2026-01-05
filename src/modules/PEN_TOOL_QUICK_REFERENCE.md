# Pen Tool - Quick Reference Card

## Your Task
Implement the `PenTool` class in `pen_tool.py` to enable freehand drawing.

## File to Edit
- `src/modules/pen_tool.py` - **ONLY EDIT THIS FILE**

## Methods to Implement

### 1. `__init__(self, canvas)`
```python
super().__init__(canvas)
self.last_x = None
self.last_y = None
```

### 2. `on_click(self, event)`
```python
self.last_x = event.x
self.last_y = event.y
```

### 3. `on_drag(self, event)`
```python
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
```

### 4. `on_release(self, event)`
```python
self.last_x = None
self.last_y = None
```

## Key Concepts

- **event.x, event.y** - Current mouse position
- **self.canvas.current_color** - Selected color
- **self.canvas.brush_size** - Selected brush size
- **self.canvas.create_line()** - Draws a line on canvas

## Testing

```bash
python src/main.py
```

Then click and drag on the canvas to test your pen tool.

## Full Guide
See `PEN_TOOL_GUIDE.md` for detailed explanations and troubleshooting.
