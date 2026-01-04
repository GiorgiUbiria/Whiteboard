#!/usr/bin/env python3
"""Text Tool - Text input"""

from tkinter import simpledialog
from modules.base_tool import BaseTool

class TextTool(BaseTool):
    """Tool for adding text to the canvas"""
    
    def __init__(self, canvas):
        super().__init__(canvas)
        self.text_id = None
    
    def on_double_click(self, event):
        """Handle double click to add text"""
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
