#!/usr/bin/env python3
"""Pen Tool - Freehand drawing"""

import tkinter as tk
from modules.base_tool import BaseTool

class PenTool(BaseTool):
    """Pen tool for freehand drawing"""
    
    def __init__(self, canvas):
        super().__init__(canvas)
        self.last_x = None
        self.last_y = None
    
    def on_click(self, event):
        self.last_x = event.x
        self.last_y = event.y
    
    def on_drag(self, event):
        if self.last_x is not None and self.last_y is not None:
            self.canvas.create_line(
                self.last_x, self.last_y,
                event.x, event.y,
                fill=self.canvas.current_color,
                width=self.canvas.brush_size,
                capstyle=tk.ROUND,
                smooth=tk.TRUE
            )
        self.last_x = event.x
        self.last_y = event.y
    
    def on_release(self, event):
        self.last_x = None
        self.last_y = None
