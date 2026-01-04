#!/usr/bin/env python3
"""Module registry - discovers and loads optional modules"""

import sys
import os
import importlib
import importlib.util

# Handle PyInstaller paths
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
    src_path = os.path.join(base_path, 'src')
    if src_path not in sys.path:
        sys.path.insert(0, src_path)

class ModuleRegistry:
    """Registry for optional modules"""
    
    def __init__(self):
        self.available_modules = {}
        self._discover_modules()
    
    def _discover_modules(self):
        """Discover which modules are available"""
        # Determine the modules directory path
        if getattr(sys, 'frozen', False):
            # Running as executable
            base_path = sys._MEIPASS
            modules_dir = os.path.join(base_path, 'src', 'modules')
            src_path = os.path.join(base_path, 'src')
        else:
            # Running as script
            base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            modules_dir = os.path.join(base_path, 'src', 'modules')
            src_path = os.path.join(base_path, 'src')
        
        # Ensure modules package exists in sys.modules for relative imports
        if 'modules' not in sys.modules:
            modules_pkg = type(sys)(f'modules')
            modules_pkg.__path__ = [modules_dir]
            modules_pkg.__file__ = os.path.join(modules_dir, '__init__.py')
            sys.modules['modules'] = modules_pkg
        
        # Load base_tool first since other modules depend on it
        try:
            base_tool_file = os.path.join(modules_dir, 'base_tool.py')
            if os.path.exists(base_tool_file):
                spec = importlib.util.spec_from_file_location('modules.base_tool', base_tool_file)
                if spec and spec.loader:
                    module = importlib.util.module_from_spec(spec)
                    sys.modules['modules.base_tool'] = module
                    spec.loader.exec_module(module)
        except Exception:
            pass
        
        module_list = [
            ('pen_tool', 'PenTool', 'pen'),
            ('shape_tools', 'RectangleTool', 'rectangle'),
            ('shape_tools', 'CircleTool', 'circle'),
            ('shape_tools', 'LineTool', 'line'),
            ('eraser_tool', 'EraserTool', 'eraser'),
            ('text_tool', 'TextTool', 'text'),
            ('toolbar_ui', 'Toolbar', 'toolbar'),
            ('state_manager', 'StateManager', 'state_manager'),
            ('file_manager', 'FileManager', 'file_manager'),
        ]
        
        for module_name, class_name, key in module_list:
            try:
                # Try standard import first
                module = importlib.import_module(f'modules.{module_name}')
                cls = getattr(module, class_name, None)
                if cls:
                    self.available_modules[key] = cls
            except (ImportError, AttributeError, ModuleNotFoundError) as e:
                # Fallback: try loading from file directly
                try:
                    module_file = os.path.join(modules_dir, f'{module_name}.py')
                    if os.path.exists(module_file):
                        spec = importlib.util.spec_from_file_location(f'modules.{module_name}', module_file)
                        if spec and spec.loader:
                            module = importlib.util.module_from_spec(spec)
                            # Add modules to sys.modules so relative imports work
                            sys.modules[f'modules.{module_name}'] = module
                            spec.loader.exec_module(module)
                            cls = getattr(module, class_name, None)
                            if cls:
                                self.available_modules[key] = cls
                except Exception as e2:
                    # Silent fail - module is optional
                    pass
    
    def get_tool(self, tool_name):
        """Get a tool class if available"""
        return self.available_modules.get(tool_name)
    
    def get_toolbar(self):
        return self.get_tool('toolbar')
    
    def get_state_manager(self):
        return self.get_tool('state_manager')
    
    def get_file_manager(self):
        return self.get_tool('file_manager')
    
    def get_all_tools(self):
        """Get all available drawing tools"""
        tools = {}
        for tool_name in ['pen', 'rectangle', 'circle', 'line', 'eraser', 'text']:
            tool_class = self.get_tool(tool_name)
            if tool_class:
                tools[tool_name] = tool_class
        return tools
    
    def get_available_modules(self):
        """Get list of available module keys"""
        return list(self.available_modules.keys())
