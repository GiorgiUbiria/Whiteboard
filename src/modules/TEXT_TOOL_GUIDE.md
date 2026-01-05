# Text Tool Implementation Guide

**Assigned to:** Krishna Harikumar  
**Module:** `text_tool.py`  
**Difficulty:** Beginner-Friendly

## Overview

Your task is to implement the **Text Tool** - a tool that allows users to add text to the canvas by double-clicking at a position. A dialog will appear asking for text input, and the text will be created at the clicked location.

## What You Need to Know

### 1. Understanding the Base Class

The `TextTool` class inherits from `BaseTool`, which provides:
- `self.canvas` - The canvas widget where drawing happens
- Note: This tool uses `on_double_click()` instead of `on_click()`

### 2. How the Text Tool Works

The text tool works differently from other tools:

1. **Double-Click** (`on_double_click`): User double-clicks on canvas → Show dialog → Get text → Create text item

Unlike other tools, there's no drag or release - just a double-click!

### 3. Getting User Input

Tkinter provides `simpledialog.askstring()` to get text input from the user:

```python
from tkinter import simpledialog

text = simpledialog.askstring(
    "Title",           # Dialog window title
    "Prompt",          # Message to show user
    initialvalue=""    # Default text in input field
)
# Returns the text entered, or None if user clicked Cancel
```

### 4. Creating Text on Canvas

The canvas has a method `create_text()` that creates text items:

```python
text_id = self.canvas.create_text(
    x, y,                    # Position on canvas
    text="Hello",            # Text to display
    fill="black",            # Text color
    font=("Arial", 12)       # Font family and size
)
```

### 5. Accessing Canvas Properties

The canvas provides:
- `self.canvas.current_color` - The currently selected color (e.g., "black", "red", "#FF0000")

### 6. Mouse Event Properties

The `event` object contains:
- `event.x` - X coordinate of mouse position
- `event.y` - Y coordinate of mouse position

## Step-by-Step Implementation

### Step 1: Import Required Modules

At the top of the file, you need:

```python
from tkinter import simpledialog
from modules.base_tool import BaseTool
```

### Step 2: Initialize the Tool (`__init__`)

```python
def __init__(self, canvas):
    super().__init__(canvas)  # Call parent constructor
    self.text_id = None       # Optional: track the text item
```

**Why?** We call the parent constructor and optionally track the text item ID (though it's not strictly necessary for basic functionality).

### Step 3: Handle Double-Click (`on_double_click`)

This is the main method! Here's what it should do:

```python
def on_double_click(self, event):
    # Step 1: Show dialog to get text input
    text = simpledialog.askstring(
        "Text Input",
        "Enter text:",
        initialvalue=""
    )
    
    # Step 2: Check if user provided text
    if text:  # text is not None and not empty
        # Step 3: Create text on canvas
        self.text_id = self.canvas.create_text(
            event.x, event.y,              # Position at click location
            text=text,                     # The text entered by user
            fill=self.canvas.current_color, # Use selected color
            font=("Arial", 12)            # Readable font
        )
```

**Why?**
- We show a dialog to get text from the user
- We check if text was provided (user might click Cancel or enter nothing)
- If text exists, we create it on the canvas at the double-click position
- We use the selected color and a readable font

## Complete Example

Here's what the complete implementation looks like:

```python
from tkinter import simpledialog
from modules.base_tool import BaseTool

class TextTool(BaseTool):
    def __init__(self, canvas):
        super().__init__(canvas)
        self.text_id = None
    
    def on_double_click(self, event):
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

## Understanding the Dialog

The `simpledialog.askstring()` function:
- Shows a popup dialog window
- Displays a prompt message
- Has an input field for the user to type
- Has OK and Cancel buttons
- Returns the text if user clicks OK
- Returns `None` if user clicks Cancel or closes the dialog

## Testing Your Implementation

1. **Run the application:**
   ```bash
   python src/main.py
   ```

2. **Test the text tool:**
   - Select the Text Tool from the toolbar
   - **Double-click** (not single click!) on the canvas
   - A dialog should appear asking for text
   - Enter some text and click OK
   - The text should appear at the location where you double-clicked
   - Try different colors from the toolbar
   - Try double-clicking at different positions

3. **What to check:**
   - ✅ Dialog appears when you double-click
   - ✅ Text appears at the click location
   - ✅ Text uses the selected color
   - ✅ Text is readable (good font size)
   - ✅ Multiple text items can be added
   - ✅ If you click Cancel, no text is added

## Common Issues and Solutions

### Issue: Nothing happens when I double-click
**Solution:** Make sure you're implementing `on_double_click()` (not `on_click()`). Also check that you're calling `super().__init__(canvas)`.

### Issue: Dialog doesn't appear
**Solution:** Make sure you've imported `simpledialog` at the top: `from tkinter import simpledialog`

### Issue: Text doesn't appear
**Solution:** Make sure you're checking `if text:` before creating text. Also verify that `create_text()` is being called with correct parameters.

### Issue: Text appears in wrong color
**Solution:** Make sure you're using `self.canvas.current_color` (not a hardcoded color).

### Issue: Text is too small or too large
**Solution:** Adjust the font size in the `font` parameter. `("Arial", 12)` is a good default, but you can try `("Arial", 14)` or `("Arial", 10)`.

### Issue: Dialog appears but text doesn't show
**Solution:** Check that you're using `if text:` (not `if text is not None:`). An empty string should not create text.

## Important Notes

### Single Click vs Double Click

- **Other tools** (pen, eraser, shapes) use `on_click()` - triggered by single click
- **Text tool** uses `on_double_click()` - triggered by double click
- This is intentional! Double-click prevents accidental text creation

### Dialog Return Value

- If user clicks **OK** with text: returns the text string
- If user clicks **OK** with empty field: returns empty string `""`
- If user clicks **Cancel**: returns `None`

That's why we check `if text:` - this handles both `None` and empty string cases.

## Resources

### Python Tkinter Documentation
- [Tkinter Canvas create_text](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/canvas.html#canvas.create_text)
- [Tkinter simpledialog](https://docs.python.org/3/library/tkinter.simpledialog.html)
- [Tkinter Events](https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/events.html)

### Learning Resources
- [Python Classes Tutorial](https://docs.python.org/3/tutorial/classes.html)
- [Tkinter Tutorial](https://realpython.com/python-gui-tkinter/)
- [Python String Methods](https://docs.python.org/3/library/stdtypes.html#string-methods)

## Need Help?

If you get stuck:
1. Review the `base_tool.py` file to understand the base class
2. Look at other tool implementations for reference (though they use different methods)
3. Check the error messages in the terminal
4. Test your code step by step - implement the dialog first, then add text creation
5. Remember: it's **double-click**, not single click!

## Success Criteria

Your implementation is complete when:
- ✅ Users can double-click to add text
- ✅ A dialog appears asking for text input
- ✅ Text appears at the double-click location
- ✅ Text uses the selected color
- ✅ Text is readable with appropriate font size
- ✅ Multiple text items can be added
- ✅ The application runs without errors
- ✅ The text tool works with all other features (undo/redo, save/load, etc.)

Good luck! 📝✨
