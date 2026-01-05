#!/usr/bin/env python3
"""
Pen Tool - Freehand drawing

YOUR TASK: Implement the PenTool class to enable freehand drawing on the canvas.

This module allows users to draw freehand lines by clicking and dragging the mouse.
The pen tool should create smooth, continuous lines as the user moves the mouse.

IMPORTANT: 
- DO NOT modify base_tool.py or any other files
- Your implementation should work with the existing canvas system
- Test your implementation by running: python src/main.py
"""

import tkinter as tk
from modules.base_tool import BaseTool

class PenTool(BaseTool):
    """
    Pen tool for freehand drawing
    
    This tool should:
    1. Track mouse position when clicked
    2. Draw lines as the mouse is dragged
    3. Create smooth, connected line segments
    4. Use the canvas's current_color and brush_size settings
    """
    
    def __init__(self, canvas):
        """
        Initialize the pen tool
        
        TODO: 
        - Call the parent class constructor using super()
        - Initialize instance variables to track the last mouse position
          (Hint: You'll need self.last_x and self.last_y, initially set to None)
        """
        # TODO: Call parent constructor
        # super().__init__(canvas)
        
        # TODO: Initialize tracking variables for mouse position
        # self.last_x = None
        # self.last_y = None
        pass
    
    def on_click(self, event):
        """
        Handle mouse click event
        
        This is called when the user clicks the mouse button on the canvas.
        You should record the starting position of the pen.
        
        TODO:
        - Store the current mouse position (event.x, event.y) in instance variables
        - This will be the starting point for the first line segment
        """
        # TODO: Store the click position
        # Hint: event.x and event.y contain the mouse coordinates
        pass
    
    def on_drag(self, event):
        """
        Handle mouse drag event
        
        This is called continuously as the user drags the mouse while holding the button.
        You should draw a line from the last position to the current position.
        
        TODO:
        1. Check if we have a previous position (last_x and last_y are not None)
        2. If yes, create a line from (last_x, last_y) to (event.x, event.y)
        3. Use self.canvas.create_line() to draw the line
        4. Set the line properties:
           - fill: self.canvas.current_color (the selected color)
           - width: self.canvas.brush_size (the selected brush size)
           - capstyle: tk.ROUND (for rounded line ends)
           - smooth: tk.TRUE (for smooth curves)
        5. Update last_x and last_y to the current position for the next segment
        
        HINT: The create_line method signature:
        canvas.create_line(x1, y1, x2, y2, fill=color, width=size, capstyle=style, smooth=bool)
        """
        # TODO: Check if we have a previous position
        # TODO: Draw a line from last position to current position
        # TODO: Update the last position to current position
        pass
    
    def on_release(self, event):
        """
        Handle mouse release event
        
        This is called when the user releases the mouse button.
        You should reset the tracking variables so the next click starts fresh.
        
        TODO:
        - Reset last_x and last_y to None
        - This ensures the next click starts a new drawing sequence
        """
        # TODO: Reset tracking variables
        pass
