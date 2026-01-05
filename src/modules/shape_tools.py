#!/usr/bin/env python3
"""
Shape Tools - Rectangle, Circle, Line

YOUR TASK: Implement three shape drawing tools: RectangleTool, CircleTool, and LineTool.

This module provides three tools for drawing geometric shapes:
- RectangleTool: Draw rectangles by clicking and dragging
- CircleTool: Draw circles/ovals by clicking and dragging
- LineTool: Draw straight lines by clicking and dragging

IMPORTANT: 
- DO NOT modify base_tool.py or any other files
- Your implementation should work with the existing canvas system
- Test your implementation by running: python src/main.py
- All three tools follow a similar pattern - implement them one at a time
"""

import tkinter as tk
from modules.base_tool import BaseTool

class RectangleTool(BaseTool):
    """
    Tool for drawing rectangles
    
    This tool should:
    1. Track the starting position when clicked
    2. Create a rectangle starting at the click point
    3. Update the rectangle as the mouse is dragged
    4. Support outline color, fill color, and line width
    """
    
    def __init__(self, canvas):
        """
        Initialize the rectangle tool
        
        TODO: 
        - Call the parent class constructor using super()
        - Initialize variables to track:
          - Start position (start_x, start_y)
          - Rectangle item ID (rect_id)
        """
        # TODO: Call parent constructor
        # super().__init__(canvas)
        
        # TODO: Initialize tracking variables
        # self.start_x = None
        # self.start_y = None
        # self.rect_id = None
        pass
    
    def on_click(self, event):
        """
        Handle mouse click event
        
        This is called when the user clicks the mouse button on the canvas.
        You should record the starting position and create an initial rectangle.
        
        TODO:
        1. Store the click position (event.x, event.y) in start_x and start_y
        2. Create a rectangle using self.canvas.create_rectangle()
           - Start and end at the same point initially (event.x, event.y, event.x, event.y)
           - outline: self.canvas.current_color (border color)
           - fill: self.canvas.fill_color or '' (fill color, empty string if None)
           - width: self.canvas.brush_size (line thickness)
        3. Store the rectangle ID in self.rect_id
        
        HINT: The create_rectangle method signature:
        canvas.create_rectangle(x1, y1, x2, y2, outline=color, fill=color, width=size)
        """
        # TODO: Store the click position
        # TODO: Create initial rectangle (start and end at same point)
        # TODO: Store the rectangle ID
        pass
    
    def on_drag(self, event):
        """
        Handle mouse drag event
        
        This is called continuously as the user drags the mouse while holding the button.
        You should update the rectangle to stretch from the start position to the current position.
        
        TODO:
        1. Check if rect_id exists (we have a rectangle to update)
        2. Use self.canvas.coords() to update the rectangle coordinates
           - From: (start_x, start_y)
           - To: (event.x, event.y)
        
        HINT: The coords method signature:
        canvas.coords(item_id, x1, y1, x2, y2)
        """
        # TODO: Check if rectangle exists
        # TODO: Update rectangle coordinates from start to current position
        pass
    
    def on_release(self, event):
        """
        Handle mouse release event
        
        This is called when the user releases the mouse button.
        You should reset the rectangle ID so the next click starts fresh.
        
        TODO:
        - Reset rect_id to None
        """
        # TODO: Reset rectangle ID
        pass

class CircleTool(BaseTool):
    """
    Tool for drawing circles/ovals
    
    This tool should:
    1. Track the starting position when clicked
    2. Create a circle/oval starting at the click point
    3. Update the circle as the mouse is dragged
    4. Support outline color, fill color, and line width
    """
    
    def __init__(self, canvas):
        """
        Initialize the circle tool
        
        TODO: 
        - Call the parent class constructor using super()
        - Initialize variables to track:
          - Start position (start_x, start_y)
          - Circle item ID (circle_id)
        """
        # TODO: Call parent constructor
        # super().__init__(canvas)
        
        # TODO: Initialize tracking variables
        # self.start_x = None
        # self.start_y = None
        # self.circle_id = None
        pass
    
    def on_click(self, event):
        """
        Handle mouse click event
        
        This is called when the user clicks the mouse button on the canvas.
        You should record the starting position and create an initial circle/oval.
        
        TODO:
        1. Store the click position (event.x, event.y) in start_x and start_y
        2. Create a circle/oval using self.canvas.create_oval()
           - Start and end at the same point initially (event.x, event.y, event.x, event.y)
           - outline: self.canvas.current_color (border color)
           - fill: self.canvas.fill_color or '' (fill color, empty string if None)
           - width: self.canvas.brush_size (line thickness)
        3. Store the circle ID in self.circle_id
        
        HINT: The create_oval method signature:
        canvas.create_oval(x1, y1, x2, y2, outline=color, fill=color, width=size)
        Note: create_oval creates an oval that fits in the bounding rectangle
        """
        # TODO: Store the click position
        # TODO: Create initial circle/oval (start and end at same point)
        # TODO: Store the circle ID
        pass
    
    def on_drag(self, event):
        """
        Handle mouse drag event
        
        This is called continuously as the user drags the mouse while holding the button.
        You should update the circle/oval to stretch from the start position to the current position.
        
        TODO:
        1. Check if circle_id exists (we have a circle to update)
        2. Use self.canvas.coords() to update the circle coordinates
           - From: (start_x, start_y)
           - To: (event.x, event.y)
        
        HINT: The coords method signature:
        canvas.coords(item_id, x1, y1, x2, y2)
        """
        # TODO: Check if circle exists
        # TODO: Update circle coordinates from start to current position
        pass
    
    def on_release(self, event):
        """
        Handle mouse release event
        
        This is called when the user releases the mouse button.
        You should reset the circle ID so the next click starts fresh.
        
        TODO:
        - Reset circle_id to None
        """
        # TODO: Reset circle ID
        pass

class LineTool(BaseTool):
    """
    Tool for drawing straight lines
    
    This tool should:
    1. Track the starting position when clicked
    2. Create a line starting at the click point
    3. Update the line as the mouse is dragged
    4. Support line color and width
    """
    
    def __init__(self, canvas):
        """
        Initialize the line tool
        
        TODO: 
        - Call the parent class constructor using super()
        - Initialize variables to track:
          - Start position (start_x, start_y)
          - Line item ID (line_id)
        """
        # TODO: Call parent constructor
        # super().__init__(canvas)
        
        # TODO: Initialize tracking variables
        # self.start_x = None
        # self.start_y = None
        # self.line_id = None
        pass
    
    def on_click(self, event):
        """
        Handle mouse click event
        
        This is called when the user clicks the mouse button on the canvas.
        You should record the starting position and create an initial line.
        
        TODO:
        1. Store the click position (event.x, event.y) in start_x and start_y
        2. Create a line using self.canvas.create_line()
           - Start and end at the same point initially (event.x, event.y, event.x, event.y)
           - fill: self.canvas.current_color (line color)
           - width: self.canvas.brush_size (line thickness)
        3. Store the line ID in self.line_id
        
        HINT: The create_line method signature:
        canvas.create_line(x1, y1, x2, y2, fill=color, width=size)
        """
        # TODO: Store the click position
        # TODO: Create initial line (start and end at same point)
        # TODO: Store the line ID
        pass
    
    def on_drag(self, event):
        """
        Handle mouse drag event
        
        This is called continuously as the user drags the mouse while holding the button.
        You should update the line to stretch from the start position to the current position.
        
        TODO:
        1. Check if line_id exists (we have a line to update)
        2. Use self.canvas.coords() to update the line coordinates
           - From: (start_x, start_y)
           - To: (event.x, event.y)
        
        HINT: The coords method signature:
        canvas.coords(item_id, x1, y1, x2, y2)
        """
        # TODO: Check if line exists
        # TODO: Update line coordinates from start to current position
        pass
    
    def on_release(self, event):
        """
        Handle mouse release event
        
        This is called when the user releases the mouse button.
        You should reset the line ID so the next click starts fresh.
        
        TODO:
        - Reset line_id to None
        """
        # TODO: Reset line ID
        pass
