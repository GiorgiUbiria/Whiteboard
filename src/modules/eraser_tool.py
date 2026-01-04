#!/usr/bin/env python3
"""Eraser Tool - Erasing functionality"""

from modules.base_tool import BaseTool

class EraserTool(BaseTool):
    """Eraser tool for removing parts of drawings"""
    
    def __init__(self, canvas):
        super().__init__(canvas)
        self.last_x = None
        self.last_y = None
    
    def on_click(self, event):
        self.last_x = event.x
        self.last_y = event.y
        self._erase_at(event.x, event.y)
    
    def on_drag(self, event):
        if self.last_x is not None and self.last_y is not None:
            self._erase_along_path(self.last_x, self.last_y, event.x, event.y)
        self.last_x = event.x
        self.last_y = event.y
    
    def _erase_at(self, x, y):
        """Erase items at given coordinates"""
        items = self.canvas.find_overlapping(
            x - self.canvas.brush_size,
            y - self.canvas.brush_size,
            x + self.canvas.brush_size,
            y + self.canvas.brush_size
        )
        for item in items:
            self.canvas.delete(item)
    
    def _erase_along_path(self, x1, y1, x2, y2):
        """Erase items along a path"""
        steps = max(abs(x2 - x1), abs(y2 - y1))
        if steps > 0:
            for i in range(steps + 1):
                t = i / steps
                x = int(x1 + t * (x2 - x1))
                y = int(y1 + t * (y2 - y1))
                self._erase_at(x, y)
    
    def on_release(self, event):
        self.last_x = None
        self.last_y = None
