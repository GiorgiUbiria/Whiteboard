# Shape Tools - Quick Reference Card

## Your Task
Implement three tools in `shape_tools.py`: RectangleTool, CircleTool, and LineTool.

## File to Edit
- `src/modules/shape_tools.py` - **ONLY EDIT THIS FILE**

## Implementation Order
1. **LineTool** (simplest - no fill)
2. **RectangleTool** (adds fill support)
3. **CircleTool** (same as rectangle, different shape)

## Common Pattern for All Tools

### 1. `__init__(self, canvas)`
```python
super().__init__(canvas)
self.start_x = None
self.start_y = None
self.shape_id = None  # rect_id, circle_id, or line_id
```

### 2. `on_click(self, event)`
```python
self.start_x = event.x
self.start_y = event.y
self.shape_id = self.canvas.create_shape(
    self.start_x, self.start_y,
    self.start_x, self.start_y,
    # ... color and size options
)
```

### 3. `on_drag(self, event)`
```python
if self.shape_id:
    self.canvas.coords(
        self.shape_id,
        self.start_x, self.start_y,
        event.x, event.y
    )
```

### 4. `on_release(self, event)`
```python
self.shape_id = None
```

## RectangleTool

### `on_click`
```python
self.rect_id = self.canvas.create_rectangle(
    self.start_x, self.start_y,
    self.start_x, self.start_y,
    outline=self.canvas.current_color,
    fill=self.canvas.fill_color or '',
    width=self.canvas.brush_size
)
```

## CircleTool

### `on_click`
```python
self.circle_id = self.canvas.create_oval(
    self.start_x, self.start_y,
    self.start_x, self.start_y,
    outline=self.canvas.current_color,
    fill=self.canvas.fill_color or '',
    width=self.canvas.brush_size
)
```

## LineTool

### `on_click`
```python
self.line_id = self.canvas.create_line(
    self.start_x, self.start_y,
    self.start_x, self.start_y,
    fill=self.canvas.current_color,
    width=self.canvas.brush_size
)
```

## Key Concepts

- **event.x, event.y** - Current mouse position
- **self.canvas.current_color** - Outline/border color
- **self.canvas.fill_color** - Fill color (may be None)
- **self.canvas.brush_size** - Line thickness
- **canvas.coords()** - Updates shape position/size
- **fill_color or ''** - Handles None (empty string = no fill)

## Canvas Methods

- `create_rectangle(x1, y1, x2, y2, outline=..., fill=..., width=...)`
- `create_oval(x1, y1, x2, y2, outline=..., fill=..., width=...)`
- `create_line(x1, y1, x2, y2, fill=..., width=...)`
- `coords(item_id, x1, y1, x2, y2)` - Update shape coordinates

## Testing

```bash
python src/main.py
```

1. Select a shape tool
2. Click and drag to draw
3. Try with/without fill (toggle checkbox)
4. Test all three tools

## Common Mistakes

❌ Forgetting to store the item ID  
❌ Not updating coordinates in `on_drag()`  
❌ Using wrong color parameter (outline vs fill)  
❌ Not handling `fill_color` being None  
❌ Resetting ID in wrong method

## Full Guide
See `SHAPE_TOOLS_GUIDE.md` for detailed explanations and troubleshooting.
