#!/usr/bin/env python3
"""Base canvas - works without any modules"""

import sys
import os

# Handle PyInstaller paths
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
    src_path = os.path.join(base_path, 'src')
    if src_path not in sys.path:
        sys.path.insert(0, src_path)

import tkinter as tk

class BaseCanvas(tk.Canvas):
    """Base canvas widget - no module dependencies"""
    
    def __init__(self, parent):
        super().__init__(parent, bg="white", width=1000, height=700, cursor="arrow")
        self.current_tool = None
        self.current_color = "black"
        self.brush_size = 3
        self.fill_color = None
        self.start_x = None
        self.start_y = None
        self.is_drawing = False
        self.tools = {}
        
        self.bind("<Button-1>", self.on_click)
        self.bind("<B1-Motion>", self.on_drag)
        self.bind("<ButtonRelease-1>", self.on_release)
        self.bind("<Double-Button-1>", self.on_double_click)
    
    def register_tool(self, tool_name, tool_instance):
        """Register a tool"""
        self.tools[tool_name] = tool_instance
    
    def on_click(self, event):
        self.start_x, self.start_y = event.x, event.y
        self.is_drawing = True
        if self.current_tool and self.current_tool in self.tools:
            self.tools[self.current_tool].on_click(event)
    
    def on_drag(self, event):
        if self.is_drawing and self.current_tool and self.current_tool in self.tools:
            self.tools[self.current_tool].on_drag(event)
    
    def on_release(self, event):
        if self.current_tool and self.current_tool in self.tools:
            self.tools[self.current_tool].on_release(event)
        self.is_drawing = False
        self.start_x = self.start_y = None
        # Save state after drawing
        if hasattr(self, 'state_manager') and self.state_manager:
            self.state_manager.save_state(self)
    
    def on_double_click(self, event):
        if self.current_tool and self.current_tool in self.tools:
            tool = self.tools[self.current_tool]
            if hasattr(tool, 'on_double_click'):
                tool.on_double_click(event)
    
    def set_tool(self, tool_name):
        if tool_name in self.tools or tool_name is None:
            self.current_tool = tool_name
            cursors = {"pen": "pencil", "rectangle": "crosshair", "circle": "crosshair",
                      "line": "crosshair", "eraser": "dotbox", "text": "xterm"}
            self.config(cursor=cursors.get(tool_name, "arrow"))
    
    def set_color(self, color):
        self.current_color = color
    
    def set_brush_size(self, size):
        self.brush_size = max(1, int(size))
    
    def set_fill_color(self, color):
        self.fill_color = color
    
    def clear(self):
        self.delete("all")
        # Save state after clearing
        if hasattr(self, 'state_manager') and self.state_manager:
            self.state_manager.save_state(self)
    
    def get_all_items(self):
        """Get all canvas items for saving"""
        items = []
        for item_id in self.find_all():
            config = {}
            for prop in ['fill', 'outline', 'width', 'text', 'font']:
                try:
                    config[prop] = self.itemcget(item_id, prop)
                except:
                    pass
            items.append({
                'type': self.type(item_id),
                'coords': self.coords(item_id),
                'config': config
            })
        return items
    
    def restore_items(self, items):
        """Restore items from saved data"""
        self.delete("all")
        for item in items:
            item_type = item['type']
            coords = item['coords']
            config = item.get('config', {})
            
            if item_type == 'line':
                self.create_line(coords, fill=config.get('fill', 'black'), width=config.get('width', 2))
            elif item_type == 'rectangle':
                self.create_rectangle(coords, outline=config.get('outline', 'black'),
                                    fill=config.get('fill', ''), width=config.get('width', 2))
            elif item_type == 'oval':
                self.create_oval(coords, outline=config.get('outline', 'black'),
                               fill=config.get('fill', ''), width=config.get('width', 2))
            elif item_type == 'text' and len(coords) >= 2:
                self.create_text(coords[0], coords[1], text=config.get('text', ''),
                               fill=config.get('fill', 'black'), font=config.get('font', ('Arial', 12)))
