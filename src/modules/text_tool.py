#!/usr/bin/env python3
"""
Text Tool - Text input

YOUR TASK: Implement the TextTool class to enable adding text to the canvas.

This module allows users to add text to the canvas by double-clicking at a position.
A dialog will appear asking for text input, and the text will be created at the clicked location.

IMPORTANT: 
- DO NOT modify base_tool.py or any other files
- Your implementation should work with the existing canvas system
- Test your implementation by running: python src/main.py
- Note: This tool uses on_double_click() instead of on_click()
"""

from tkinter import simpledialog
from modules.base_tool import BaseTool

class TextTool(BaseTool):
    """
    Tool for adding text to the canvas
    
    This tool should:
    1. Show a text input dialog when user double-clicks
    2. Create text on the canvas at the click location
    3. Use the canvas's current_color for text color
    4. Use a readable font (e.g., Arial, size 12)
    """
    
    def __init__(self, canvas):
        """
        Initialize the text tool
        
        TODO: 
        - Call the parent class constructor using super()
        - Optionally initialize a variable to track the text item ID
          (Hint: self.text_id = None)
        """
        # TODO: Call parent constructor
        # super().__init__(canvas)
        
        # TODO: Initialize text_id variable (optional, for tracking)
        # self.text_id = None
        pass
    
    def on_double_click(self, event):
        """
        Handle double-click event to add text
        
        This is called when the user double-clicks the mouse on the canvas.
        You should show a dialog to get text input, then create text on the canvas.
        
        TODO:
        1. Use simpledialog.askstring() to show a dialog and get text from user
           - Title: "Text Input"
           - Prompt: "Enter text:"
           - Initial value: "" (empty string)
        2. Check if the user provided text (not None and not empty string)
        3. If text was provided, use self.canvas.create_text() to create text
           - Position: event.x, event.y (where user double-clicked)
           - Text: the text entered by user
           - Fill color: self.canvas.current_color
           - Font: ("Arial", 12) or similar
        
        HINT: 
        - simpledialog.askstring("Title", "Prompt", initialvalue="") returns the text or None
        - canvas.create_text(x, y, text="...", fill="color", font=("Arial", 12))
        - Store the result in self.text_id if you want to track it
        """
        # TODO: Show dialog to get text input from user
        # text = simpledialog.askstring("Text Input", "Enter text:", initialvalue="")
        
        # TODO: Check if text was provided (not None and not empty)
        # if text:
        
        # TODO: Create text on canvas at the click position
        # self.text_id = self.canvas.create_text(
        #     event.x, event.y,
        #     text=text,
        #     fill=self.canvas.current_color,
        #     font=("Arial", 12)
        # )
        pass
