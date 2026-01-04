#!/usr/bin/env python3
"""
Text Tool - Text input

TODO: YOUR ASSIGNMENT - Implement the Text Tool Module

DESCRIPTION:
The Text Tool allows users to add text to the canvas by double-clicking at a position.
It should open a dialog for text input and then create text at the clicked location.

RESOURCES:
- Base Tool Documentation: See src/modules/base_tool.py
- Tkinter Canvas Documentation: https://docs.python.org/3/library/tkinter.html#canvas-objects
- Tkinter simpledialog: https://docs.python.org/3/library/tkinter.simpledialog.html
- Project README: See README.md in project root

VIDEO GUIDES:
- How to clone repository: https://www.youtube.com/watch?v=q9wc7hUrW8U
- How to create Pull Request: https://www.youtube.com/watch?v=nCKdihvneS0

IMPLEMENTATION GUIDE:
1. This class should inherit from BaseTool
2. Implement on_double_click() method (note: not on_click)
3. Use tkinter.simpledialog.askstring() to get text input
4. Use canvas.create_text() to add text to canvas
5. Access canvas.current_color for text color

STEP-BY-STEP:
1. In __init__, call super().__init__(canvas) and initialize any variables needed
   (Hint: You might want to track the text item ID, though it's optional)
   
2. In on_double_click(event), implement the text input functionality:
   - Import simpledialog at the top: from tkinter import simpledialog
   - Use simpledialog.askstring("Title", "Prompt", initialvalue="") to get user input
   - Check if user entered text (not None and not empty)
   - If text provided, use canvas.create_text() to create text item
   - Position at event.x, event.y
   - Use canvas.current_color for fill color
   - Set font like ("Arial", 12)

EXAMPLE CODE STRUCTURE:
- simpledialog.askstring("Text Input", "Enter text:", initialvalue="")
- canvas.create_text(x, y, text="...", fill=color, font=("Arial", 12))

TESTING:
- Select Text Tool
- Double-click on canvas - dialog should appear
- Enter text and click OK - text should appear at click location
- Try different colors
"""

from tkinter import simpledialog
from modules.base_tool import BaseTool

class TextTool(BaseTool):
    """Tool for adding text to the canvas"""
    
    def __init__(self, canvas):
        # TODO: Call super().__init__(canvas) to initialize base class
        # TODO: Initialize any variables you need (optional: track text_id)
        super().__init__(canvas)
        self.text_id = None
    
    def on_double_click(self, event):
        """
        TODO: Handle double click to add text
        
        This is called when user double-clicks on the canvas.
        You should:
        1. Show a dialog to get text input from user
        2. If user provided text, create a text item on the canvas
        3. Position text at event.x, event.y
        
        Hint: Use simpledialog.askstring("Text Input", "Enter text:", initialvalue="")
        Hint: Use self.canvas.create_text(event.x, event.y, text=..., fill=..., font=...)
        Hint: Use self.canvas.current_color for text color
        Hint: Font can be ("Arial", 12)
        """
        # TODO: Implement this method
        # Step 1: Get text input from user using simpledialog.askstring()
        text = simpledialog.askstring(
            "Text Input",
            "Enter text:",
            initialvalue=""
        )
        # Step 2: If text is provided (not None and not empty), create text on canvas
        if text:
            self.text_id = self.canvas.create_text(
                event.x, event.y,
                text=text,
                fill=self.canvas.current_color,
                font=("Arial", 12)
            )
