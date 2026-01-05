#!/usr/bin/env python3
"""
Eraser Tool - Erasing functionality

YOUR TASK: Implement the EraserTool class to enable erasing parts of drawings on the canvas.

This module allows users to erase parts of their drawings by clicking and dragging the mouse.
The eraser tool should remove any canvas items (lines, shapes, text) that it touches.

IMPORTANT: 
- DO NOT modify base_tool.py or any other files
- Your implementation should work with the existing canvas system
- Test your implementation by running: python src/main.py
"""

from modules.base_tool import BaseTool

class EraserTool(BaseTool):
    """
    Eraser tool for removing parts of drawings
    
    This tool should:
    1. Track mouse position when clicked
    2. Erase items at the click point
    3. Erase items along the path as the mouse is dragged
    4. Use the canvas's brush_size to determine eraser size
    """
    
    def __init__(self, canvas):
        """
        Initialize the eraser tool
        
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
        You should erase items at the click point and record the starting position.
        
        TODO:
        1. Store the current mouse position (event.x, event.y) in instance variables
        2. Call self._erase_at(event.x, event.y) to erase items at the click point
        """
        # TODO: Store the click position
        # TODO: Erase items at the click point
        pass
    
    def on_drag(self, event):
        """
        Handle mouse drag event
        
        This is called continuously as the user drags the mouse while holding the button.
        You should erase items along the path from the last position to the current position.
        
        TODO:
        1. Check if we have a previous position (last_x and last_y are not None)
        2. If yes, call self._erase_along_path() to erase along the path
        3. Update last_x and last_y to the current position for the next segment
        
        HINT: Use self._erase_along_path(self.last_x, self.last_y, event.x, event.y)
        """
        # TODO: Check if we have a previous position
        # TODO: Erase along the path from last position to current position
        # TODO: Update the last position to current position
        pass
    
    def _erase_at(self, x, y):
        """
        Erase items at given coordinates
        
        This helper method finds all canvas items that overlap with a square area
        centered at (x, y) and deletes them.
        
        TODO:
        1. Use self.canvas.find_overlapping() to find items in the eraser area
           - The area should be a square centered at (x, y)
           - The size should be based on self.canvas.brush_size
           - Parameters: (x - size, y - size, x + size, y + size)
        2. Loop through the found items and delete each one using self.canvas.delete()
        
        HINT: 
        - find_overlapping(x1, y1, x2, y2) returns a tuple of item IDs
        - delete(item_id) removes an item from the canvas
        - The eraser size should be self.canvas.brush_size
        """
        # TODO: Find items overlapping with the eraser area
        # TODO: Delete each overlapping item
        pass
    
    def _erase_along_path(self, x1, y1, x2, y2):
        """
        Erase items along a path from point (x1, y1) to (x2, y2)
        
        This helper method erases items at multiple points along a straight line
        to create a continuous erasing effect as the user drags.
        
        TODO:
        1. Calculate the number of steps needed (use max(abs(x2-x1), abs(y2-y1)))
        2. If steps > 0, loop through intermediate points:
           - For each step i from 0 to steps:
             - Calculate t = i / steps (a value from 0.0 to 1.0)
             - Calculate x = x1 + t * (x2 - x1)  (linear interpolation)
             - Calculate y = y1 + t * (y2 - y1)  (linear interpolation)
             - Convert x and y to integers
             - Call self._erase_at(x, y) for each point
        
        HINT:
        - This creates a smooth erasing effect by checking multiple points along the path
        - Linear interpolation: point = start + t * (end - start)
        - Use int() to convert coordinates to integers
        """
        # TODO: Calculate number of steps
        # TODO: Loop through intermediate points along the path
        # TODO: For each point, call _erase_at() to erase items there
        pass
    
    def on_release(self, event):
        """
        Handle mouse release event
        
        This is called when the user releases the mouse button.
        You should reset the tracking variables so the next click starts fresh.
        
        TODO:
        - Reset last_x and last_y to None
        - This ensures the next click starts a new erasing sequence
        """
        # TODO: Reset tracking variables
        pass
