# Toolbar UI Implementation Guide

**Assigned to:** Tigran Harutyunyan  
**Module:** `toolbar_ui.py`  
**Difficulty:** Intermediate

## Overview

Your task is to implement the **Toolbar** - a user interface sidebar that provides tool selection, color picking, brush size control, and action buttons. This is a UI module that creates buttons, labels, and widgets using Tkinter.

## What You Need to Know

### 1. Understanding Tkinter Widgets

The toolbar uses several Tkinter widgets:

- **Frame** - Container for organizing widgets
- **Label** - Text display
- **Button** - Clickable buttons
- **Scale** - Slider for numeric input
- **Checkbutton** - Checkbox for boolean options
- **colorchooser** - Dialog for color selection
- **messagebox** - Dialog for confirmations

### 2. Layout Management

Tkinter uses layout managers to position widgets:

- **pack()** - Stacks widgets vertically or horizontally
- **grid()** - Arranges widgets in a grid (rows and columns)

### 3. Event Handling

Widgets use `command` parameter to handle clicks:

```python
button = tk.Button(parent, text="Click Me", command=self._handle_click)
```

### 4. Lambda Functions

Use lambda to pass parameters to callback functions:

```python
# Without lambda (wrong - all buttons call with last value)
for i in range(5):
    btn = tk.Button(..., command=lambda: self.do_something(i))

# With lambda (correct - each button has its own value)
for i in range(5):
    btn = tk.Button(..., command=lambda x=i: self.do_something(x))
```

## Step-by-Step Implementation

### Step 1: Initialize the Toolbar (`__init__`)

```python
def __init__(self, parent, canvas, state_manager=None):
    super().__init__(parent, width=200, bg="#f0f0f0", relief=tk.RAISED, bd=2)
    self.canvas = canvas
    self.state_manager = state_manager
    self.pack_propagate(False)
    self.tool_buttons = {}
    self._create_widgets()
```

**Why?**
- `super().__init__()` creates the Frame widget
- `width=200` sets toolbar width
- `bg="#f0f0f0"` sets background color (light gray)
- `relief=tk.RAISED` gives it a raised border
- `pack_propagate(False)` prevents frame from shrinking
- `tool_buttons = {}` stores button references for later updates

### Step 2: Create Widget Structure (`_create_widgets`)

```python
def _create_widgets(self):
    # Title
    tk.Label(self, text="Tools", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)
    
    # Tool buttons
    self._create_tool_buttons()
    
    # Separator
    tk.Frame(self, height=2, bg="#ccc").pack(fill=tk.X, padx=10, pady=10)
    
    # Color section
    self._create_color_section()
    
    # ... more sections
```

**Why?** This organizes the toolbar into logical sections with separators.

### Step 3: Create Tool Buttons (`_create_tool_buttons`)

```python
def _create_tool_buttons(self):
    tk.Label(self, text="Drawing Tools", font=("Arial", 10, "bold"), bg="#f0f0f0").pack(pady=(0, 5))
    
    tools_frame = tk.Frame(self, bg="#f0f0f0")
    tools_frame.pack(padx=10, pady=5)
    
    tools = [("Pen", "pen"), ("Rectangle", "rectangle"), ("Circle", "circle"),
             ("Line", "line"), ("Eraser", "eraser"), ("Text", "text")]
    
    for tool_name, tool_id in tools:
        btn = tk.Button(
            tools_frame, 
            text=tool_name, 
            width=15,
            command=lambda t=tool_id: self._select_tool(t),
            relief=tk.RAISED, 
            bg="#e0e0e0", 
            activebackground="#d0d0d0"
        )
        btn.pack(pady=3)
        self.tool_buttons[tool_id] = btn
    
    self._select_tool("pen")  # Set default
```

**Why?**
- We create buttons for each tool
- `lambda t=tool_id` captures the tool_id for each button
- We store buttons in a dictionary to update their appearance later
- We set "pen" as the default tool

### Step 4: Select Tool (`_select_tool`)

```python
def _select_tool(self, tool_id):
    self.canvas.set_tool(tool_id)
    for tid, btn in self.tool_buttons.items():
        if tid == tool_id:
            btn.config(relief=tk.SUNKEN, bg="#4CAF50", fg="white")
        else:
            btn.config(relief=tk.RAISED, bg="#e0e0e0", fg="black")
```

**Why?**
- We set the tool on the canvas
- We update button appearance: selected (green, sunken) vs unselected (gray, raised)

### Step 5: Create Color Section (`_create_color_section`)

```python
def _create_color_section(self):
    tk.Label(self, text="Colors", font=("Arial", 10, "bold"), bg="#f0f0f0").pack(pady=(0, 5))
    
    colors_frame = tk.Frame(self, bg="#f0f0f0")
    colors_frame.pack(padx=10, pady=5)
    
    preset_colors = [("Black", "black"), ("Red", "red"), ("Blue", "blue"), ...]
    
    for i, (name, color) in enumerate(preset_colors):
        row, col = i // 2, i % 2  # 2 columns
        btn = tk.Button(
            colors_frame, 
            text="", 
            width=4, 
            height=2, 
            bg=color,
            command=lambda c=color: self._select_color(c),
            relief=tk.RAISED, 
            bd=2
        )
        btn.grid(row=row, column=col, padx=2, pady=2)
    
    # Custom color button
    tk.Button(self, text="Custom Color...", command=self._pick_custom_color,
             bg="#e0e0e0").pack(pady=5, padx=10, fill=tk.X)
    
    # Fill checkbox
    self.fill_var = tk.BooleanVar()
    tk.Checkbutton(self, text="Fill Shapes", variable=self.fill_var,
                  command=self._toggle_fill, bg="#f0f0f0").pack(pady=5)
```

**Why?**
- We use `grid()` for color buttons (2 columns)
- `i // 2` gives row, `i % 2` gives column
- Empty text with colored background creates color swatches
- Checkbox uses `BooleanVar()` to track state

### Step 6: Select Color (`_select_color`)

```python
def _select_color(self, color):
    self.canvas.set_color(color)
    if self.fill_var.get():
        self.canvas.set_fill_color(color)
```

**Why?** We set the color on canvas, and if fill is enabled, also set fill color.

### Step 7: Pick Custom Color (`_pick_custom_color`)

```python
def _pick_custom_color(self):
    color = colorchooser.askcolor(title="Choose Color")
    if color[1]:  # color[1] is the hex string, color[0] is RGB tuple
        self.canvas.set_color(color[1])
        if self.fill_var.get():
            self.canvas.set_fill_color(color[1])
```

**Why?** `colorchooser.askcolor()` returns `((r, g, b), "#hexcolor")`. We use `color[1]` for the hex string.

### Step 8: Create Brush Size Section (`_create_brush_size_section`)

```python
def _create_brush_size_section(self):
    tk.Label(self, text="Brush Size", font=("Arial", 10, "bold"), bg="#f0f0f0").pack(pady=(0, 5))
    
    self.size_var = tk.IntVar(value=3)
    size_scale = tk.Scale(
        self, 
        from_=1, 
        to=20, 
        orient=tk.HORIZONTAL,
        variable=self.size_var, 
        command=self._update_brush_size,
        bg="#f0f0f0", 
        length=180
    )
    size_scale.pack(pady=5, padx=10)
    
    self.size_display = tk.Label(self, text="Size: 3", bg="#f0f0f0", font=("Arial", 9))
    self.size_display.pack()
```

**Why?**
- `IntVar()` stores the numeric value
- `Scale` creates a slider widget
- `command` is called when slider moves
- We display the current size in a label

### Step 9: Update Brush Size (`_update_brush_size`)

```python
def _update_brush_size(self, value):
    size = int(float(value))
    self.canvas.set_brush_size(size)
    self.size_display.config(text=f"Size: {size}")
```

**Why?** The slider passes value as string, so we convert to int and update both canvas and display.

### Step 10: Create Action Buttons (`_create_action_buttons`)

```python
def _create_action_buttons(self):
    tk.Label(self, text="Actions", font=("Arial", 10, "bold"), bg="#f0f0f0").pack(pady=(0, 5))
    
    actions_frame = tk.Frame(self, bg="#f0f0f0")
    actions_frame.pack(padx=10, pady=5)
    
    tk.Button(actions_frame, text="Undo (Ctrl+Z)", command=self._undo,
             width=15, bg="#e0e0e0").pack(pady=3)
    tk.Button(actions_frame, text="Redo (Ctrl+Y)", command=self._redo,
             width=15, bg="#e0e0e0").pack(pady=3)
    tk.Button(actions_frame, text="Clear Canvas", command=self._clear,
             width=15, bg="#ff6b6b", fg="white").pack(pady=3)
```

**Why?** We create buttons for undo, redo, and clear actions.

### Step 11: Undo/Redo Methods

```python
def _undo(self):
    if self.state_manager:
        self.state_manager.undo(self.canvas)

def _redo(self):
    if self.state_manager:
        self.state_manager.redo(self.canvas)
```

**Why?** We check if state_manager exists (it's optional), then call undo/redo.

### Step 12: Clear Method

```python
def _clear(self):
    if messagebox.askyesno("Clear Canvas", "Are you sure you want to clear the canvas?"):
        self.canvas.clear()
```

**Why?** We show a confirmation dialog before clearing the canvas.

## Understanding Tkinter Concepts

### Pack Layout

```python
widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
```

- `side` - Which side to pack (LEFT, RIGHT, TOP, BOTTOM)
- `fill` - Fill available space (X, Y, BOTH, NONE)
- `expand` - Expand to fill extra space (True/False)
- `padx`, `pady` - Padding

### Grid Layout

```python
widget.grid(row=0, column=0, padx=2, pady=2)
```

- `row`, `column` - Position in grid
- `padx`, `pady` - Padding

### Variables

```python
self.size_var = tk.IntVar(value=3)  # Integer variable
self.fill_var = tk.BooleanVar()      # Boolean variable
```

Variables are used to track widget state and can be shared between widgets.

## Testing Your Implementation

1. **Run the application:**
   ```bash
   python src/main.py
   ```

2. **Test the toolbar:**
   - ✅ Toolbar appears on the right side
   - ✅ Tool buttons work (click to select tools)
   - ✅ Selected tool is highlighted (green)
   - ✅ Color buttons work (click to change color)
   - ✅ Custom color picker works
   - ✅ Brush size slider works
   - ✅ Fill checkbox works
   - ✅ Undo/Redo buttons work
   - ✅ Clear button shows confirmation and clears canvas

## Common Issues and Solutions

### Issue: Buttons don't appear
**Solution:** Make sure you're calling `pack()` or `grid()` on each widget.

### Issue: All buttons call the same function with wrong value
**Solution:** Use `lambda t=tool_id: self._select_tool(t)` (capture the value in lambda).

### Issue: Toolbar is too narrow or too wide
**Solution:** Adjust `width=200` in `__init__` or use `pack_propagate(False)`.

### Issue: Color picker doesn't work
**Solution:** Make sure you're using `color[1]` (the hex string), not `color[0]` (RGB tuple).

### Issue: Slider value is string
**Solution:** Convert with `int(float(value))` in `_update_brush_size`.

### Issue: Fill checkbox doesn't work
**Solution:** Make sure you're using `BooleanVar()` and checking `self.fill_var.get()`.

## Resources

### Python Tkinter Documentation
- [Tkinter Frame](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/frame.html)
- [Tkinter Button](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/button.html)
- [Tkinter Scale](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/scale.html)
- [Tkinter Checkbutton](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/checkbutton.html)
- [Tkinter colorchooser](https://docs.python.org/3/library/tkinter.colorchooser.html)
- [Tkinter messagebox](https://docs.python.org/3/library/tkinter.messagebox.html)

### Learning Resources
- [Tkinter Tutorial](https://realpython.com/python-gui-tkinter/)
- [Python Lambda Functions](https://realpython.com/python-lambda/)

## Need Help?

If you get stuck:
1. Review Tkinter widget documentation
2. Test widgets one section at a time
3. Check error messages in terminal
4. Look at Tkinter examples online
5. Test lambda functions separately if they're not working

## Success Criteria

Your implementation is complete when:
- ✅ Toolbar appears and is properly laid out
- ✅ All tool buttons work and show selected state
- ✅ Color selection works (preset and custom)
- ✅ Brush size slider works and updates display
- ✅ Fill checkbox works
- ✅ Undo/Redo buttons work (if state_manager available)
- ✅ Clear button shows confirmation and works
- ✅ The application runs without errors
- ✅ Toolbar integrates with all other features

Good luck! 🎨✨
