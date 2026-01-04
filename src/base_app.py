#!/usr/bin/env python3
"""Base application - works with 0-8 optional modules"""

import sys
import os

# Handle PyInstaller paths
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
    src_path = os.path.join(base_path, 'src')
    if src_path not in sys.path:
        sys.path.insert(0, src_path)

import tkinter as tk
import tkinter.messagebox as messagebox
from base_canvas import BaseCanvas
from module_registry import ModuleRegistry

class BaseWhiteboardApp:
    """Application that works with or without modules"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Digital White Board")
        self.root.geometry("1200x800")
        self.root.minsize(800, 600)
        
        self.registry = ModuleRegistry()
        self.state_manager = None
        self.file_manager = None
        self.toolbar = None
        
        self.main_container = tk.Frame(self.root)
        self.main_container.pack(fill=tk.BOTH, expand=True)
        
        self.canvas = BaseCanvas(self.main_container)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self._load_modules()
        self._create_menu()
        self._setup_shortcuts()
    
    def _load_modules(self):
        """Load optional modules if available"""
        # State Manager
        StateManager = self.registry.get_state_manager()
        if StateManager:
            self.state_manager = StateManager()
            self.canvas.state_manager = self.state_manager
        
        # Drawing Tools
        for tool_name, tool_class in self.registry.get_all_tools().items():
            try:
                self.canvas.register_tool(tool_name, tool_class(self.canvas))
            except:
                pass
        
        # Toolbar
        Toolbar = self.registry.get_toolbar()
        if Toolbar:
            try:
                self.toolbar = Toolbar(self.main_container, self.canvas, self.state_manager)
                self.toolbar.pack(side=tk.RIGHT, fill=tk.Y, padx=5, pady=5)
            except:
                pass
        
        # File Manager
        FileManager = self.registry.get_file_manager()
        if FileManager:
            try:
                self.file_manager = FileManager(self.canvas, self.root)
            except:
                pass
    
    def _create_menu(self):
        """Create menu bar"""
        menubar = tk.Menu(self.root)
        
        # File Menu
        file_menu = tk.Menu(menubar, tearoff=0)
        if self.file_manager:
            file_menu.add_command(label="New", command=self._new_file, accelerator="Ctrl+N")
            file_menu.add_command(label="Open...", command=self._open_file, accelerator="Ctrl+O")
            file_menu.add_command(label="Save", command=self._save_file, accelerator="Ctrl+S")
            file_menu.add_command(label="Save As...", command=self._save_as_file)
            file_menu.add_separator()
            file_menu.add_command(label="Export as PNG...", command=self._export_png)
            file_menu.add_command(label="Export as JPG...", command=self._export_jpg)
        else:
            file_menu.add_command(label="(File Manager not available)", state="disabled")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=file_menu)
        
        # Edit Menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        if self.state_manager:
            edit_menu.add_command(label="Undo", command=self._undo, accelerator="Ctrl+Z")
            edit_menu.add_command(label="Redo", command=self._redo, accelerator="Ctrl+Y")
        else:
            edit_menu.add_command(label="(State Manager not available)", state="disabled")
        edit_menu.add_separator()
        edit_menu.add_command(label="Clear Canvas", command=self.canvas.clear)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        
        # Help Menu
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="About", command=self._show_about)
        help_menu.add_command(label="Loaded Modules", command=self._show_modules)
        menubar.add_cascade(label="Help", menu=help_menu)
        
        self.root.config(menu=menubar)
    
    def _setup_shortcuts(self):
        """Setup keyboard shortcuts"""
        if self.state_manager:
            self.root.bind('<Control-z>', lambda e: self._undo())
            self.root.bind('<Control-y>', lambda e: self._redo())
        if self.file_manager:
            self.root.bind('<Control-s>', lambda e: self._save_file())
            self.root.bind('<Control-o>', lambda e: self._open_file())
            self.root.bind('<Control-n>', lambda e: self._new_file())
    
    def _new_file(self):
        if self.file_manager:
            self.canvas.clear()
            if self.state_manager:
                self.state_manager.clear()
    
    def _open_file(self):
        if self.file_manager:
            self.file_manager.load_file()
    
    def _save_file(self):
        if self.file_manager:
            self.file_manager.save_file()
    
    def _save_as_file(self):
        if self.file_manager:
            self.file_manager.save_as_file()
    
    def _export_png(self):
        if self.file_manager:
            self.file_manager.export_png()
    
    def _export_jpg(self):
        if self.file_manager:
            self.file_manager.export_jpg()
    
    def _undo(self):
        if self.state_manager:
            self.state_manager.undo(self.canvas)
    
    def _redo(self):
        if self.state_manager:
            self.state_manager.redo(self.canvas)
    
    def _show_about(self):
        modules = self.registry.get_available_modules()
        messagebox.showinfo(
            "About",
            f"Advanced Digital White Board\n\n"
            f"Loaded Modules: {len(modules)}/8\n"
            f"Modules: {', '.join(modules) if modules else 'None'}\n\n"
            f"Works with 0-8 optional modules."
        )
    
    def _show_modules(self):
        modules = self.registry.get_available_modules()
        if modules:
            messagebox.showinfo("Loaded Modules", "\n".join([f"✓ {m}" for m in modules]))
        else:
            messagebox.showinfo("Loaded Modules", "No modules loaded.\nRunning in minimal mode.")
