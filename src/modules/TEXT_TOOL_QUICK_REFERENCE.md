# Text Tool - Quick Reference Card

## Your Task
Implement the `TextTool` class in `text_tool.py` to enable adding text to the canvas.

## File to Edit
- `src/modules/text_tool.py` - **ONLY EDIT THIS FILE**

## Important: Double-Click, Not Single Click!
This tool uses `on_double_click()` instead of `on_click()`.

## Methods to Implement

### 1. `__init__(self, canvas)`
```python
super().__init__(canvas)
self.text_id = None  # Optional
```

### 2. `on_double_click(self, event)`
```python
from tkinter import simpledialog

text = simpledialog.askstring(
    "Text Input",
    "Enter text:",
    initialvalue=""
)
if text:
    self.text_id = self.canvas.create_text(
        event.x, event.y,
        text=text,
        fill=self.canvas.current_color,
        font=("Arial", 12)
    )
```

## Key Concepts

- **event.x, event.y** - Position where user double-clicked
- **self.canvas.current_color** - Selected text color
- **simpledialog.askstring()** - Shows dialog to get text input
- **self.canvas.create_text()** - Creates text on canvas
- **Double-click** - Not single click! Must double-click to trigger

## Dialog Return Values

- User clicks OK with text → returns text string
- User clicks OK with empty field → returns `""` (empty string)
- User clicks Cancel → returns `None`

That's why we check `if text:` - handles both `None` and empty string.

## Testing

```bash
python src/main.py
```

1. Select Text Tool from toolbar
2. **Double-click** (not single click!) on canvas
3. Enter text in dialog
4. Click OK
5. Text should appear at click location

## Common Mistakes

❌ Using `on_click()` instead of `on_double_click()`  
❌ Forgetting to import `simpledialog`  
❌ Not checking `if text:` before creating text  
❌ Using hardcoded color instead of `self.canvas.current_color`

## Full Guide
See `TEXT_TOOL_GUIDE.md` for detailed explanations and troubleshooting.
