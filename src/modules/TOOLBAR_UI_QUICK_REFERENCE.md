# Toolbar UI - Quick Reference Card

## Your Task
Implement the `Toolbar` class in `toolbar_ui.py` to create the user interface sidebar.

## File to Edit
- `src/modules/toolbar_ui.py` - **ONLY EDIT THIS FILE**

## Key Tkinter Widgets

### Frame
```python
frame = tk.Frame(parent, bg="#f0f0f0")
frame.pack()  # or .grid()
```

### Label
```python
label = tk.Label(parent, text="Text", font=("Arial", 14, "bold"), bg="#f0f0f0")
label.pack(pady=10)
```

### Button
```python
btn = tk.Button(parent, text="Click", command=self._handler, width=15, bg="#e0e0e0")
btn.pack(pady=3)
```

### Scale (Slider)
```python
var = tk.IntVar(value=3)
scale = tk.Scale(parent, from_=1, to=20, variable=var, command=self._update)
scale.pack()
```

### Checkbutton
```python
var = tk.BooleanVar()
check = tk.Checkbutton(parent, text="Fill", variable=var, command=self._toggle)
check.pack()
```

## Layout Methods

### Pack
```python
widget.pack(side=tk.LEFT, fill=tk.X, padx=10, pady=5)
```

### Grid
```python
widget.grid(row=0, column=0, padx=2, pady=2)
```

## Lambda Functions (Important!)

```python
# WRONG - all buttons use last value
for i in range(5):
    btn = tk.Button(..., command=lambda: self.do(i))

# CORRECT - each button captures its own value
for i in range(5):
    btn = tk.Button(..., command=lambda x=i: self.do(x))
```

## Color Chooser

```python
from tkinter import colorchooser

color = colorchooser.askcolor(title="Choose Color")
# Returns: ((r, g, b), "#hexcolor")
# Use color[1] for hex string
if color[1]:
    self.canvas.set_color(color[1])
```

## Message Box

```python
from tkinter import messagebox

if messagebox.askyesno("Title", "Message"):
    # User clicked Yes
    pass
```

## Canvas Methods

- `self.canvas.set_tool(tool_id)` - Set active tool
- `self.canvas.set_color(color)` - Set color
- `self.canvas.set_fill_color(color)` - Set fill color
- `self.canvas.set_brush_size(size)` - Set brush size
- `self.canvas.clear()` - Clear canvas

## State Manager

```python
if self.state_manager:
    self.state_manager.undo(self.canvas)
    self.state_manager.redo(self.canvas)
```

## Common Patterns

### Button with Lambda
```python
btn = tk.Button(..., command=lambda t=tool_id: self._select_tool(t))
```

### Grid Layout (2 columns)
```python
for i, item in enumerate(items):
    row, col = i // 2, i % 2
    btn.grid(row=row, column=col)
```

### Update Widget
```python
widget.config(text="New Text", bg="red")
```

## Testing

```bash
python src/main.py
```

Check:
- ✅ Toolbar appears
- ✅ All buttons work
- ✅ Colors work
- ✅ Slider works
- ✅ Checkbox works
- ✅ Actions work

## Common Mistakes

❌ Forgetting to pack/grid widgets  
❌ Lambda capturing wrong value  
❌ Using color[0] instead of color[1]  
❌ Not converting slider value to int  
❌ Forgetting to check if state_manager exists

## Full Guide
See `TOOLBAR_UI_GUIDE.md` for detailed explanations and troubleshooting.
