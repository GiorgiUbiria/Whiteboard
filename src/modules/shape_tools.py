#!/usr/bin/env python3
"""Shape Tools - Rectangle, Circle, Line"""

import tkinter as tk
from modules.base_tool import BaseTool

class RectangleTool(BaseTool):
    """Tool for drawing rectangles"""
    
    def __init__(self, canvas):
        super().__init__(canvas)
        self.start_x = None
        self.start_y = None
        self.rect_id = None
    
    def on_click(self, event):
        self.start_x = event.x
        self.start_y = event.y
        self.rect_id = self.canvas.create_rectangle(
            self.start_x, self.start_y,
            self.start_x, self.start_y,
            outline=self.canvas.current_color,
            fill=self.canvas.fill_color or '',
            width=self.canvas.brush_size
        )
    
    def on_drag(self, event):
        if self.rect_id:
            self.canvas.coords(
                self.rect_id,
                self.start_x, self.start_y,
                event.x, event.y
            )
    
    def on_release(self, event):
        self.rect_id = None

class CircleTool(BaseTool):
    """Tool for drawing circles/ovals"""
    
    def __init__(self, canvas):
        super().__init__(canvas)
        self.start_x = None
        self.start_y = None
        self.circle_id = None
    
    def on_click(self, event):
        self.start_x = event.x
        self.start_y = event.y
        self.circle_id = self.canvas.create_oval(
            self.start_x, self.start_y,
            self.start_x, self.start_y,
            outline=self.canvas.current_color,
            fill=self.canvas.fill_color or '',
            width=self.canvas.brush_size
        )
    
    def on_drag(self, event):
        if self.circle_id:
            self.canvas.coords(
                self.circle_id,
                self.start_x, self.start_y,
                event.x, event.y
            )
    
    def on_release(self, event):
        self.circle_id = None

class LineTool(BaseTool):
    """Tool for drawing straight lines"""
    
    def __init__(self, canvas):
        super().__init__(canvas)
        self.start_x = None
        self.start_y = None
        self.line_id = None
    
    def on_click(self, event):
        self.start_x = event.x
        self.start_y = event.y
        self.line_id = self.canvas.create_line(
            self.start_x, self.start_y,
            self.start_x, self.start_y,
            fill=self.canvas.current_color,
            width=self.canvas.brush_size
        )
    
    def on_drag(self, event):
        if self.line_id:
            self.canvas.coords(
                self.line_id,
                self.start_x, self.start_y,
                event.x, event.y
            )
    
    def on_release(self, event):
        self.line_id = None
