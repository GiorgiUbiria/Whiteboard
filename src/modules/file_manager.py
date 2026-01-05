#!/usr/bin/env python3
"""
File Manager - Save, Load, Export

YOUR TASK: Implement the FileManager class to enable saving, loading, and exporting whiteboard drawings.

This module provides file operations:
- Save whiteboard to .wb file (JSON format)
- Load whiteboard from .wb file
- Export canvas as PNG image
- Export canvas as JPG image

IMPORTANT: 
- DO NOT modify base_canvas.py or any other files
- Your implementation should work with the existing canvas system
- Test your implementation by running: python src/main.py
- You'll need to understand JSON, file I/O, and PIL/Pillow for image export
"""

import tkinter as tk
from tkinter import filedialog, messagebox
import json
from PIL import Image, ImageDraw
import os

class FileManager:
    """
    File manager for save, load, and export operations
    
    This class handles:
    1. Saving canvas state to JSON files (.wb format)
    2. Loading canvas state from JSON files
    3. Exporting canvas as PNG images
    4. Exporting canvas as JPG images
    """
    
    def __init__(self, canvas, root):
        """
        Initialize the file manager
        
        TODO:
        1. Store canvas reference: self.canvas = canvas
        2. Store root window reference: self.root = root
        3. Initialize current_file to None: self.current_file = None
           (This tracks the currently open file)
        """
        # TODO: Store canvas reference
        # TODO: Store root reference
        # TODO: Initialize current_file to None
        pass
    
    def save_file(self, filename=None):
        """
        Save whiteboard to file
        
        This saves the current canvas state to a JSON file.
        
        TODO:
        1. If filename is None, try to use self.current_file
        2. If still no filename, call self.save_as_file() and return
        3. Use try/except to handle errors
        4. Inside try:
           - Get all items from canvas: items = self.canvas.get_all_items()
           - Create data dictionary: data = {'version': '1.0', 'items': items}
           - Open file for writing: with open(filename, 'w') as f:
           - Write JSON: json.dump(data, f, indent=2)
           - Show success message: messagebox.showinfo("Success", "File saved successfully!")
           - Update current_file: self.current_file = filename
        5. In except block:
           - Show error message: messagebox.showerror("Error", f"Failed to save file: {str(e)}")
        
        HINT:
        - json.dump() writes Python objects to JSON format
        - indent=2 makes the JSON file readable
        """
        # TODO: Check if filename provided, use current_file if not
        # TODO: If no filename, call save_as_file() and return
        # TODO: Try to save the file
        # TODO: Get items from canvas and create data dictionary
        # TODO: Write JSON to file
        # TODO: Show success message and update current_file
        # TODO: Handle errors with error message
        pass
    
    def save_as_file(self):
        """
        Save file with new name (shows file dialog)
        
        This shows a file dialog to let the user choose where to save.
        
        TODO:
        1. Use filedialog.asksaveasfilename() to show save dialog:
           - defaultextension=".wb"
           - filetypes=[("Whiteboard Files", "*.wb"), ("All Files", "*.*")]
        2. If filename is returned (not empty):
           - Call self.save_file(filename)
        
        HINT:
        - filedialog.asksaveasfilename() returns the filename or empty string
        - defaultextension adds .wb if user doesn't type extension
        """
        # TODO: Show file save dialog
        # TODO: If filename provided, call save_file() with it
        pass
    
    def load_file(self, filename=None):
        """
        Load whiteboard from file
        
        This loads a saved canvas state from a JSON file.
        
        TODO:
        1. If filename is None:
           - Show file open dialog: filedialog.askopenfilename()
           - defaultextension=".wb"
           - filetypes=[("Whiteboard Files", "*.wb"), ("All Files", "*.*")]
        2. If filename is provided:
           - Use try/except to handle errors
           - Inside try:
             - Open file for reading: with open(filename, 'r') as f:
             - Load JSON: data = json.load(f)
             - Restore items to canvas: self.canvas.restore_items(data.get('items', []))
             - Update current_file: self.current_file = filename
             - Show success message: messagebox.showinfo("Success", "File opened successfully!")
           - In except block:
             - Show error message: messagebox.showerror("Error", f"Failed to open file: {str(e)}")
        
        HINT:
        - json.load() reads JSON from file and converts to Python objects
        - data.get('items', []) safely gets items, defaults to empty list
        """
        # TODO: If no filename, show file open dialog
        # TODO: If filename provided, try to load it
        # TODO: Read JSON from file
        # TODO: Restore items to canvas
        # TODO: Update current_file and show success message
        # TODO: Handle errors with error message
        pass
    
    def export_png(self, filename=None):
        """
        Export canvas as PNG image
        
        This exports the canvas as a PNG image file.
        
        TODO:
        1. If filename is None:
           - Show file save dialog: filedialog.asksaveasfilename()
           - defaultextension=".png"
           - filetypes=[("PNG Files", "*.png"), ("All Files", "*.*")]
        2. If filename is provided:
           - Call self._export_image(filename, "PNG")
        """
        # TODO: If no filename, show file save dialog for PNG
        # TODO: If filename provided, call _export_image with "PNG"
        pass
    
    def export_jpg(self, filename=None):
        """
        Export canvas as JPG image
        
        This exports the canvas as a JPG image file.
        
        TODO:
        1. If filename is None:
           - Show file save dialog: filedialog.asksaveasfilename()
           - defaultextension=".jpg"
           - filetypes=[("JPG Files", "*.jpg"), ("All Files", "*.*")]
        2. If filename is provided:
           - Call self._export_image(filename, "JPEG")
           (Note: PIL uses "JPEG" not "JPG" for format)
        """
        # TODO: If no filename, show file save dialog for JPG
        # TODO: If filename provided, call _export_image with "JPEG"
        pass
    
    def _safe_int(self, value):
        """
        Safely convert value to int, handling strings and floats
        
        This helper method converts various value types to integers safely.
        Used when reading width values that might be strings like "3.0".
        
        TODO:
        1. If value is None, return 2 (default width)
        2. Try to convert:
           - Convert to string: str(value)
           - Convert to float: float(str(value))
           - Convert to int: int(float(str(value)))
        3. If conversion fails (ValueError or TypeError), return 2
        
        HINT:
        - Some values come as strings like "3.0"
        - We need to convert: string → float → int
        """
        # TODO: If value is None, return default (2)
        # TODO: Try to convert value to int (via string and float)
        # TODO: If conversion fails, return default (2)
        pass
    
    def _export_image(self, filename, format):
        """
        Export canvas to image file (PNG or JPEG)
        
        This is the core export method that converts canvas items to an image.
        
        TODO:
        1. Use try/except to handle errors
        2. Inside try:
           - Get canvas dimensions: width = self.canvas.winfo_width(), height = self.canvas.winfo_height()
           - If dimensions are invalid (<= 1), use defaults: width, height = 1000, 700
           - Create new image: image = Image.new("RGB", (width, height), "white")
           - Create draw object: draw = ImageDraw.Draw(image)
           - Get all items: items = self.canvas.get_all_items()
           - Loop through items:
             - Get item_type, coords, config from item_data
             - Use try/except for each item (some might fail)
             - Draw based on type:
               - 'line': draw.line([(x1,y1), (x2,y2)], fill=color, width=width_val)
               - 'rectangle': draw.rectangle([(x1,y1), (x2,y2)], outline=color, fill=fill_color, width=width_val)
               - 'oval': draw.ellipse([(x1,y1), (x2,y2)], outline=color, fill=fill_color, width=width_val)
               - 'text': draw.text((x, y), text=text, fill=color)
           - Save image: image.save(filename, format)
           - Show success message
        3. In except block:
           - Show error message
        
        HINT:
        - PIL Image.new() creates a new image
        - ImageDraw.Draw() creates a drawing context
        - Use self._safe_int() for width values
        - Some items might fail to draw, so use try/except for each
        """
        # TODO: Try to export image
        # TODO: Get canvas dimensions
        # TODO: Create PIL Image and ImageDraw objects
        # TODO: Get all items from canvas
        # TODO: Loop through items and draw them
        # TODO: Handle different item types (line, rectangle, oval, text)
        # TODO: Save image and show success message
        # TODO: Handle errors with error message
        pass
