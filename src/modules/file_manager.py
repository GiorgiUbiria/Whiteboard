#!/usr/bin/env python3
"""File Manager - Save, Load, Export"""

import tkinter as tk
from tkinter import filedialog, messagebox
import json
from PIL import Image, ImageDraw
import os

class FileManager:
    """File manager for save, load, and export operations"""
    
    def __init__(self, canvas, root):
        self.canvas = canvas
        self.root = root
        self.current_file = None
    
    def save_file(self, filename=None):
        """Save whiteboard to file"""
        if not filename:
            filename = self.current_file
        if not filename:
            self.save_as_file()
            return
        
        try:
            items = self.canvas.get_all_items()
            data = {'version': '1.0', 'items': items}
            with open(filename, 'w') as f:
                json.dump(data, f, indent=2)
            messagebox.showinfo("Success", "File saved successfully!")
            self.current_file = filename
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file: {str(e)}")
    
    def save_as_file(self):
        """Save file with new name"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".wb",
            filetypes=[("Whiteboard Files", "*.wb"), ("All Files", "*.*")]
        )
        if filename:
            self.save_file(filename)
    
    def load_file(self, filename=None):
        """Load whiteboard from file"""
        if not filename:
            filename = filedialog.askopenfilename(
                defaultextension=".wb",
                filetypes=[("Whiteboard Files", "*.wb"), ("All Files", "*.*")]
            )
        
        if filename:
            try:
                with open(filename, 'r') as f:
                    data = json.load(f)
                self.canvas.restore_items(data.get('items', []))
                self.current_file = filename
                messagebox.showinfo("Success", "File opened successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open file: {str(e)}")
    
    def export_png(self, filename=None):
        """Export canvas as PNG image"""
        if not filename:
            filename = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG Files", "*.png"), ("All Files", "*.*")]
            )
        if filename:
            self._export_image(filename, "PNG")
    
    def export_jpg(self, filename=None):
        """Export canvas as JPG image"""
        if not filename:
            filename = filedialog.asksaveasfilename(
                defaultextension=".jpg",
                filetypes=[("JPG Files", "*.jpg"), ("All Files", "*.*")]
            )
        if filename:
            self._export_image(filename, "JPEG")
    
    def _safe_int(self, value):
        """Safely convert value to int, handling strings and floats"""
        if value is None:
            return 2
        try:
            return int(float(str(value)))
        except (ValueError, TypeError):
            return 2
    
    def _export_image(self, filename, format):
        """Export canvas to image file"""
        try:
            width = self.canvas.winfo_width()
            height = self.canvas.winfo_height()
            if width <= 1 or height <= 1:
                width, height = 1000, 700
            
            image = Image.new("RGB", (width, height), "white")
            draw = ImageDraw.Draw(image)
            
            items = self.canvas.get_all_items()
            for item_data in items:
                item_type = item_data['type']
                coords = item_data['coords']
                config = item_data.get('config', {})
                
                try:
                    if item_type == 'line' and len(coords) >= 4:
                        width_val = self._safe_int(config.get('width', 2))
                        draw.line([(coords[0], coords[1]), (coords[2], coords[3])],
                                 fill=config.get('fill', 'black'), width=width_val)
                    elif item_type == 'rectangle' and len(coords) >= 4:
                        width_val = self._safe_int(config.get('width', 2))
                        draw.rectangle([(coords[0], coords[1]), (coords[2], coords[3])],
                                     outline=config.get('outline', 'black'),
                                     fill=config.get('fill', None), width=width_val)
                    elif item_type == 'oval' and len(coords) >= 4:
                        width_val = self._safe_int(config.get('width', 2))
                        draw.ellipse([(coords[0], coords[1]), (coords[2], coords[3])],
                                   outline=config.get('outline', 'black'),
                                   fill=config.get('fill', None), width=width_val)
                    elif item_type == 'text' and len(coords) >= 2:
                        draw.text((coords[0], coords[1]), config.get('text', ''),
                                 fill=config.get('fill', 'black'))
                except Exception:
                    continue
            
            image.save(filename, format)
            messagebox.showinfo("Success", f"Image exported successfully to {filename}!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export image: {str(e)}")
