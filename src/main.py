#!/usr/bin/env python3
"""Main application entry point"""

import sys
import os

# Add src directory to path for PyInstaller
if getattr(sys, 'frozen', False):
    # Running as compiled executable
    base_path = sys._MEIPASS
    src_path = os.path.join(base_path, 'src')
else:
    # Running as script
    base_path = os.path.dirname(os.path.abspath(__file__))
    src_path = base_path

sys.path.insert(0, src_path)

import tkinter as tk
from base_app import BaseWhiteboardApp

def main():
    root = tk.Tk()
    app = BaseWhiteboardApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
