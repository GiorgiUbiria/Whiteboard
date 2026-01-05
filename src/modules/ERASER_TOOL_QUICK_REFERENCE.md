# Eraser Tool - Quick Reference Card

## Your Task
Implement the `EraserTool` class in `eraser_tool.py` to enable erasing functionality.

## File to Edit
- `src/modules/eraser_tool.py` - **ONLY EDIT THIS FILE**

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
self._erase_at(event.x, event.y)
```

### 3. `on_drag(self, event)`
```python
if self.last_x is not None and self.last_y is not None:
    self._erase_along_path(self.last_x, self.last_y, event.x, event.y)
self.last_x = event.x
self.last_y = event.y
```

### 4. `_erase_at(self, x, y)`
```python
size = self.canvas.brush_size
items = self.canvas.find_overlapping(
    x - size, y - size,
    x + size, y + size
)
for item in items:
    self.canvas.delete(item)
```

### 5. `_erase_along_path(self, x1, y1, x2, y2)`
```python
steps = max(abs(x2 - x1), abs(y2 - y1))
if steps > 0:
    for i in range(steps + 1):
        t = i / steps
        x = int(x1 + t * (x2 - x1))
        y = int(y1 + t * (y2 - y1))
        self._erase_at(x, y)
```

### 6. `on_release(self, event)`
```python
self.last_x = None
self.last_y = None
```

## Key Concepts

- **event.x, event.y** - Current mouse position
- **self.canvas.brush_size** - Eraser size
- **self.canvas.find_overlapping()** - Finds items in an area
- **self.canvas.delete()** - Removes an item from canvas
- **Linear interpolation** - Calculate points between two endpoints

## Linear Interpolation Formula

```
point = start + t * (end - start)
where t goes from 0.0 to 1.0
```

## Testing

```bash
python src/main.py
```

1. Draw something first (using pen or shapes)
2. Select eraser tool
3. Click and drag over the drawing
4. Items should be erased

## Full Guide
See `ERASER_TOOL_GUIDE.md` for detailed explanations and troubleshooting.
