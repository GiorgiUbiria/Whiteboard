#!/usr/bin/env python3
"""
Toolbar UI - Tool selection, colors, brush size

YOUR TASK: Implement the Toolbar class to create a user interface for tool selection, color picking, brush size control, and actions.

This module creates a sidebar toolbar that provides:
- Tool selection buttons (Pen, Rectangle, Circle, Line, Eraser, Text)
- Color selection (preset colors + custom color picker)
- Brush size slider
- Action buttons (Undo, Redo, Clear)
- Fill toggle checkbox

IMPORTANT: 
- DO NOT modify base_app.py, base_canvas.py, or any other files
- Your implementation should work with the existing canvas system
- Test your implementation by running: python src/main.py
- This is a UI module - you'll be creating buttons, labels, and widgets
"""

import tkinter as tk
from tkinter import colorchooser, messagebox

class Toolbar(tk.Frame):
    """
    Toolbar widget with tools, colors, and settings
    
    This toolbar should:
    1. Display tool selection buttons
    2. Provide color selection (preset + custom)
    3. Allow brush size adjustment
    4. Provide action buttons (undo/redo/clear)
    5. Support fill toggle for shapes
    """
    
    def __init__(self, parent, canvas, state_manager=None):
        """
        Initialize the toolbar
        
        TODO:
        1. Call parent constructor: super().__init__(parent, width=200, bg="#f0f0f0", relief=tk.RAISED, bd=2)
        2. Store references: self.canvas = canvas, self.state_manager = state_manager
        3. Disable pack propagation: self.pack_propagate(False)
        4. Initialize tool_buttons dictionary: self.tool_buttons = {}
        5. Call self._create_widgets() to build the UI
        """
        # TODO: Initialize the frame
        # super().__init__(parent, width=200, bg="#f0f0f0", relief=tk.RAISED, bd=2)
        
        # TODO: Store references
        # self.canvas = canvas
        # self.state_manager = state_manager
        
        # TODO: Disable pack propagation
        # self.pack_propagate(False)
        
        # TODO: Initialize tool_buttons dictionary
        # self.tool_buttons = {}
        
        # TODO: Create all widgets
        # self._create_widgets()
        pass
    
    def _create_widgets(self):
        """
        Create all toolbar widgets
        
        This method organizes the toolbar into sections.
        
        TODO:
        1. Create a label "Tools" with font ("Arial", 14, "bold"), pack with pady=10
        2. Call self._create_tool_buttons()
        3. Create a separator frame (height=2, bg="#ccc"), pack with fill=tk.X, padx=10, pady=10
        4. Call self._create_color_section()
        5. Create another separator frame
        6. Call self._create_brush_size_section()
        7. Create another separator frame
        8. Call self._create_action_buttons()
        """
        # TODO: Create "Tools" label
        # tk.Label(self, text="Tools", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)
        
        # TODO: Create tool buttons section
        # self._create_tool_buttons()
        
        # TODO: Create separator
        # tk.Frame(self, height=2, bg="#ccc").pack(fill=tk.X, padx=10, pady=10)
        
        # TODO: Create color section
        # self._create_color_section()
        
        # TODO: Create separator
        # tk.Frame(self, height=2, bg="#ccc").pack(fill=tk.X, padx=10, pady=10)
        
        # TODO: Create brush size section
        # self._create_brush_size_section()
        
        # TODO: Create separator
        # tk.Frame(self, height=2, bg="#ccc").pack(fill=tk.X, padx=10, pady=10)
        
        # TODO: Create action buttons section
        # self._create_action_buttons()
        pass
    
    def _create_tool_buttons(self):
        """
        Create tool selection buttons
        
        TODO:
        1. Create a label "Drawing Tools" with font ("Arial", 10, "bold"), pack with pady=(0, 5)
        2. Create a frame for buttons: tools_frame = tk.Frame(self, bg="#f0f0f0"), pack with padx=10, pady=5
        3. Define tools list: [("Pen", "pen"), ("Rectangle", "rectangle"), ("Circle", "circle"), ("Line", "line"), ("Eraser", "eraser"), ("Text", "text")]
        4. Loop through tools and create a button for each:
           - Button with text=tool_name, width=15
           - command=lambda t=tool_id: self._select_tool(t)
           - relief=tk.RAISED, bg="#e0e0e0", activebackground="#d0d0d0"
           - pack with pady=3
           - Store in self.tool_buttons[tool_id] = btn
        5. Call self._select_tool("pen") to set default tool
        """
        # TODO: Create "Drawing Tools" label
        # TODO: Create tools frame
        # TODO: Define tools list
        # TODO: Create button for each tool
        # TODO: Set default tool to "pen"
        pass
    
    def _select_tool(self, tool_id):
        """
        Select a drawing tool and update button appearance
        
        TODO:
        1. Call self.canvas.set_tool(tool_id) to set the active tool
        2. Loop through all tool buttons in self.tool_buttons.items():
           - If tool_id matches: set relief=tk.SUNKEN, bg="#4CAF50", fg="white" (selected style)
           - Otherwise: set relief=tk.RAISED, bg="#e0e0e0", fg="black" (unselected style)
        """
        # TODO: Set the tool on canvas
        # TODO: Update button appearances (selected vs unselected)
        pass
    
    def _create_color_section(self):
        """
        Create color selection section
        
        TODO:
        1. Create a label "Colors" with font ("Arial", 10, "bold"), pack with pady=(0, 5)
        2. Create a frame for color buttons: colors_frame = tk.Frame(self, bg="#f0f0f0"), pack with padx=10, pady=5
        3. Define preset colors: [("Black", "black"), ("Red", "red"), ("Blue", "blue"), ("Green", "green"), ("Yellow", "yellow"), ("Orange", "orange"), ("Purple", "purple"), ("Pink", "pink"), ("Brown", "brown"), ("Gray", "gray")]
        4. Loop through colors with enumerate():
           - Calculate row = i // 2, col = i % 2 (2 columns)
           - Create button with text="", width=4, height=2, bg=color
           - command=lambda c=color: self._select_color(c)
           - relief=tk.RAISED, bd=2
           - Use .grid(row=row, column=col, padx=2, pady=2)
        5. Create "Custom Color..." button, pack with pady=5, padx=10, fill=tk.X
        6. Create fill checkbox: self.fill_var = tk.BooleanVar()
        7. Create Checkbutton with text="Fill Shapes", variable=self.fill_var, command=self._toggle_fill, pack with pady=5
        """
        # TODO: Create "Colors" label
        # TODO: Create colors frame
        # TODO: Define preset colors list
        # TODO: Create color buttons in a 2-column grid
        # TODO: Create "Custom Color..." button
        # TODO: Create fill checkbox
        pass
    
    def _select_color(self, color):
        """
        Select a color
        
        TODO:
        1. Call self.canvas.set_color(color) to set the color
        2. If fill is enabled (self.fill_var.get()):
           - Call self.canvas.set_fill_color(color)
        """
        # TODO: Set color on canvas
        # TODO: If fill enabled, also set fill color
        pass
    
    def _pick_custom_color(self):
        """
        Open color picker dialog
        
        TODO:
        1. Use colorchooser.askcolor(title="Choose Color") to show color picker
        2. Check if color[1] exists (user selected a color)
        3. If yes:
           - Call self.canvas.set_color(color[1])
           - If fill is enabled: call self.canvas.set_fill_color(color[1])
        
        HINT: colorchooser.askcolor() returns a tuple: ((r, g, b), "#hexcolor")
        """
        # TODO: Show color picker dialog
        # TODO: If color selected, set it on canvas
        # TODO: If fill enabled, also set fill color
        pass
    
    def _toggle_fill(self):
        """
        Toggle fill for shapes
        
        TODO:
        1. If self.fill_var.get() is True:
           - Call self.canvas.set_fill_color(self.canvas.current_color)
        2. Else:
           - Call self.canvas.set_fill_color(None)
        """
        # TODO: If fill enabled, set fill color to current color
        # TODO: If fill disabled, set fill color to None
        pass
    
    def _create_brush_size_section(self):
        """
        Create brush size control
        
        TODO:
        1. Create a label "Brush Size" with font ("Arial", 10, "bold"), pack with pady=(0, 5)
        2. Create IntVar: self.size_var = tk.IntVar(value=3)
        3. Create Scale widget:
           - from_=1, to=20, orient=tk.HORIZONTAL
           - variable=self.size_var, command=self._update_brush_size
           - bg="#f0f0f0", length=180
           - pack with pady=5, padx=10
        4. Create label for size display: self.size_display = tk.Label(self, text="Size: 3", bg="#f0f0f0", font=("Arial", 9))
        5. Pack the size display label
        """
        # TODO: Create "Brush Size" label
        # TODO: Create IntVar for size
        # TODO: Create Scale widget
        # TODO: Create size display label
        pass
    
    def _update_brush_size(self, value):
        """
        Update brush size
        
        TODO:
        1. Convert value to int: size = int(float(value))
        2. Call self.canvas.set_brush_size(size)
        3. Update display label: self.size_display.config(text=f"Size: {size}")
        """
        # TODO: Convert value to int
        # TODO: Set brush size on canvas
        # TODO: Update display label
        pass
    
    def _create_action_buttons(self):
        """
        Create action buttons (Undo, Redo, Clear)
        
        TODO:
        1. Create a label "Actions" with font ("Arial", 10, "bold"), pack with pady=(0, 5)
        2. Create a frame: actions_frame = tk.Frame(self, bg="#f0f0f0"), pack with padx=10, pady=5
        3. Create "Undo (Ctrl+Z)" button:
           - command=self._undo, width=15
           - bg="#e0e0e0", activebackground="#d0d0d0"
           - pack with pady=3
        4. Create "Redo (Ctrl+Y)" button (same style)
        5. Create "Clear Canvas" button:
           - command=self._clear, width=15
           - bg="#ff6b6b", activebackground="#ff5252", fg="white"
           - pack with pady=3
        """
        # TODO: Create "Actions" label
        # TODO: Create actions frame
        # TODO: Create Undo button
        # TODO: Create Redo button
        # TODO: Create Clear button
        pass
    
    def _undo(self):
        """
        Undo last action
        
        TODO:
        1. Check if self.state_manager exists
        2. If yes, call self.state_manager.undo(self.canvas)
        """
        # TODO: Check if state_manager exists
        # TODO: Call undo method
        pass
    
    def _redo(self):
        """
        Redo last undone action
        
        TODO:
        1. Check if self.state_manager exists
        2. If yes, call self.state_manager.redo(self.canvas)
        """
        # TODO: Check if state_manager exists
        # TODO: Call redo method
        pass
    
    def _clear(self):
        """
        Clear the canvas
        
        TODO:
        1. Show confirmation dialog: messagebox.askyesno("Clear Canvas", "Are you sure you want to clear the canvas?")
        2. If user confirms (returns True):
           - Call self.canvas.clear()
        """
        # TODO: Show confirmation dialog
        # TODO: If confirmed, clear the canvas
        pass
