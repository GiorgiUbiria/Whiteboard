#!/usr/bin/env python3
"""
Base Tool Class - Shared by all tool modules
This file should be kept as-is by all team members
"""

class BaseTool:
    """Base class for all drawing tools"""
    
    def __init__(self, canvas):
        self.canvas = canvas
    
    def on_click(self, event):
        """Called when mouse is clicked"""
        pass
    
    def on_drag(self, event):
        """Called when mouse is dragged"""
        pass
    
    def on_release(self, event):
        """Called when mouse is released"""
        pass
