#!/usr/bin/env python3
"""Toolbar UI - Tool selection, colors, brush size"""

import tkinter as tk
from tkinter import colorchooser, messagebox

class Toolbar(tk.Frame):
    """Toolbar widget with tools, colors, and settings"""
    
    def __init__(self, parent, canvas, state_manager=None):
        super().__init__(parent, width=200, bg="#f0f0f0", relief=tk.RAISED, bd=2)
        self.canvas = canvas
        self.state_manager = state_manager
        self.pack_propagate(False)
        self.tool_buttons = {}
        self._create_widgets()
    
    def _create_widgets(self):
        """Create all toolbar widgets"""
        tk.Label(self, text="Tools", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)
        self._create_tool_buttons()
        
        tk.Frame(self, height=2, bg="#ccc").pack(fill=tk.X, padx=10, pady=10)
        self._create_color_section()
        
        tk.Frame(self, height=2, bg="#ccc").pack(fill=tk.X, padx=10, pady=10)
        self._create_brush_size_section()
        
        tk.Frame(self, height=2, bg="#ccc").pack(fill=tk.X, padx=10, pady=10)
        self._create_action_buttons()
    
    def _create_tool_buttons(self):
        """Create tool selection buttons"""
        tk.Label(self, text="Drawing Tools", font=("Arial", 10, "bold"), bg="#f0f0f0").pack(pady=(0, 5))
        tools_frame = tk.Frame(self, bg="#f0f0f0")
        tools_frame.pack(padx=10, pady=5)
        
        tools = [("Pen", "pen"), ("Rectangle", "rectangle"), ("Circle", "circle"),
                ("Line", "line"), ("Eraser", "eraser"), ("Text", "text")]
        
        for tool_name, tool_id in tools:
            btn = tk.Button(tools_frame, text=tool_name, width=15,
                          command=lambda t=tool_id: self._select_tool(t),
                          relief=tk.RAISED, bg="#e0e0e0", activebackground="#d0d0d0")
            btn.pack(pady=3)
            self.tool_buttons[tool_id] = btn
        
        self._select_tool("pen")
    
    def _select_tool(self, tool_id):
        """Select a drawing tool"""
        self.canvas.set_tool(tool_id)
        for tid, btn in self.tool_buttons.items():
            if tid == tool_id:
                btn.config(relief=tk.SUNKEN, bg="#4CAF50", fg="white")
            else:
                btn.config(relief=tk.RAISED, bg="#e0e0e0", fg="black")
    
    def _create_color_section(self):
        """Create color selection section"""
        tk.Label(self, text="Colors", font=("Arial", 10, "bold"), bg="#f0f0f0").pack(pady=(0, 5))
        colors_frame = tk.Frame(self, bg="#f0f0f0")
        colors_frame.pack(padx=10, pady=5)
        
        preset_colors = [("Black", "black"), ("Red", "red"), ("Blue", "blue"), ("Green", "green"),
                        ("Yellow", "yellow"), ("Orange", "orange"), ("Purple", "purple"),
                        ("Pink", "pink"), ("Brown", "brown"), ("Gray", "gray")]
        
        for i, (name, color) in enumerate(preset_colors):
            row, col = i // 2, i % 2
            btn = tk.Button(colors_frame, text="", width=4, height=2, bg=color,
                          activebackground=color, command=lambda c=color: self._select_color(c),
                          relief=tk.RAISED, bd=2)
            btn.grid(row=row, column=col, padx=2, pady=2)
        
        tk.Button(self, text="Custom Color...", command=self._pick_custom_color,
                 bg="#e0e0e0", activebackground="#d0d0d0").pack(pady=5, padx=10, fill=tk.X)
        
        self.fill_var = tk.BooleanVar()
        tk.Checkbutton(self, text="Fill Shapes", variable=self.fill_var,
                      command=self._toggle_fill, bg="#f0f0f0").pack(pady=5)
    
    def _select_color(self, color):
        """Select a color"""
        self.canvas.set_color(color)
        if self.fill_var.get():
            self.canvas.set_fill_color(color)
    
    def _pick_custom_color(self):
        """Open color picker dialog"""
        color = colorchooser.askcolor(title="Choose Color")
        if color[1]:
            self.canvas.set_color(color[1])
            if self.fill_var.get():
                self.canvas.set_fill_color(color[1])
    
    def _toggle_fill(self):
        """Toggle fill for shapes"""
        if self.fill_var.get():
            self.canvas.set_fill_color(self.canvas.current_color)
        else:
            self.canvas.set_fill_color(None)
    
    def _create_brush_size_section(self):
        """Create brush size control"""
        tk.Label(self, text="Brush Size", font=("Arial", 10, "bold"), bg="#f0f0f0").pack(pady=(0, 5))
        self.size_var = tk.IntVar(value=3)
        size_scale = tk.Scale(self, from_=1, to=20, orient=tk.HORIZONTAL,
                            variable=self.size_var, command=self._update_brush_size,
                            bg="#f0f0f0", length=180)
        size_scale.pack(pady=5, padx=10)
        self.size_display = tk.Label(self, text="Size: 3", bg="#f0f0f0", font=("Arial", 9))
        self.size_display.pack()
    
    def _update_brush_size(self, value):
        """Update brush size"""
        size = int(float(value))
        self.canvas.set_brush_size(size)
        self.size_display.config(text=f"Size: {size}")
    
    def _create_action_buttons(self):
        """Create action buttons"""
        tk.Label(self, text="Actions", font=("Arial", 10, "bold"), bg="#f0f0f0").pack(pady=(0, 5))
        actions_frame = tk.Frame(self, bg="#f0f0f0")
        actions_frame.pack(padx=10, pady=5)
        
        tk.Button(actions_frame, text="Undo (Ctrl+Z)", command=self._undo,
                 width=15, bg="#e0e0e0", activebackground="#d0d0d0").pack(pady=3)
        tk.Button(actions_frame, text="Redo (Ctrl+Y)", command=self._redo,
                 width=15, bg="#e0e0e0", activebackground="#d0d0d0").pack(pady=3)
        tk.Button(actions_frame, text="Clear Canvas", command=self._clear,
                 width=15, bg="#ff6b6b", activebackground="#ff5252", fg="white").pack(pady=3)
    
    def _undo(self):
        """Undo last action"""
        if self.state_manager:
            self.state_manager.undo(self.canvas)
    
    def _redo(self):
        """Redo last undone action"""
        if self.state_manager:
            self.state_manager.redo(self.canvas)
    
    def _clear(self):
        """Clear the canvas"""
        if messagebox.askyesno("Clear Canvas", "Are you sure you want to clear the canvas?"):
            self.canvas.clear()
