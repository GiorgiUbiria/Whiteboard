# Welcome, Wilna! 👋

## Your Assignment: File Manager Module

You've been assigned to implement the **File Manager** - the system that enables saving, loading, and exporting whiteboard drawings. This is the most complex module, involving JSON file I/O, file dialogs, and image export.

## What's Been Set Up For You

✅ **Your branch is ready:** `wilnawilson17@gmail.com`  
✅ **Template created:** `src/modules/file_manager.py` with TODO comments  
✅ **Guide documents:** Detailed instructions and quick reference  
✅ **All other modules:** Fully functional and ready to use

## Files You Need to Know About

### 📝 Files to Edit (YOUR WORK)
- **`src/modules/file_manager.py`** - This is the ONLY file you need to edit
  - Contains the FileManager class with TODO comments
  - Has detailed explanations for each method
  - Includes save, load, and export functionality

### 📚 Help Files (READ THESE)
- **`src/modules/FILE_MANAGER_GUIDE.md`** - Complete step-by-step guide
- **`src/modules/FILE_MANAGER_QUICK_REFERENCE.md`** - Quick code snippets

### 🔍 Reference Files (DON'T EDIT)
- **`src/base_canvas.py`** - Canvas widget (already works)
- **`src/base_app.py`** - Application class (already works)
- All other module files - Already implemented by your teammates

## Getting Started

### Step 1: Understand Your Task
Read `src/modules/FILE_MANAGER_GUIDE.md` - it explains JSON, file dialogs, and PIL/Pillow for image export.

### Step 2: Open the File
Open `src/modules/file_manager.py` in your code editor.

### Step 3: Implement Section by Section
**Recommended order:**
1. `__init__` (simple initialization)
2. `save_file` and `save_as_file` (JSON saving)
3. `load_file` (JSON loading)
4. `export_png` and `export_jpg` (simple wrappers)
5. `_safe_int` (helper method)
6. `_export_image` (complex image export)

### Step 4: Test Your Work
```bash
python src/main.py
```

Test each feature as you implement it!

## What the File Manager Should Do

When implemented correctly, the file manager will:
- ✅ Save whiteboard drawings to .wb files (JSON format)
- ✅ Load whiteboard drawings from .wb files
- ✅ Export canvas as PNG images
- ✅ Export canvas as JPG images
- ✅ Show file dialogs for user interaction
- ✅ Show success/error messages
- ✅ Handle file errors gracefully
- ✅ Work with all drawing tools

## Current Status

- ✅ Application runs (but file operations don't work yet - that's your job!)
- ✅ All drawing tools work (pen, eraser, shapes, text)
- ✅ Toolbar works
- ✅ Canvas works (get_all_items, restore_items methods exist)
- ✅ Menu has File options (they just need implementation)

## Key Concepts You'll Learn

### 1. JSON File I/O
You'll learn how to save and load data using JSON format.

### 2. File Dialogs
You'll learn how to show file save/open dialogs to users.

### 3. PIL/Pillow Image Export
You'll learn how to create images and draw on them using PIL/Pillow.

### 4. Error Handling
You'll learn how to handle file operation errors gracefully.

## Need Help?

1. **Read the guide:** `src/modules/FILE_MANAGER_GUIDE.md` has detailed explanations
2. **Check the quick reference:** `src/modules/FILE_MANAGER_QUICK_REFERENCE.md` has code snippets
3. **Test incrementally:** Implement one method at a time and test it
4. **Check PIL installation:** Make sure Pillow is installed: `pip install Pillow`
5. **Test with simple cases:** Start with save/load, then move to export

## Important Notes

⚠️ **DO NOT modify:**
- `base_canvas.py`
- `base_app.py`
- Any other module files
- Files outside the `src/modules/` directory

✅ **DO:**
- Edit only `file_manager.py`
- Implement one method at a time
- Test each method as you complete it
- Use try/except for all file operations
- Ask questions if you're stuck
- Commit your work when done

## Critical: PIL Format Names

**For image export, use:**
- `"PNG"` for PNG files
- `"JPEG"` for JPG files (NOT "JPG"!)

PIL uses "JPEG" as the format name, even though file extension is .jpg.

## Testing Checklist

Before you're done, make sure:
- [ ] Application runs without errors
- [ ] Save creates .wb files
- [ ] Load restores drawings from .wb files
- [ ] Export PNG creates PNG images
- [ ] Export JPG creates JPG images
- [ ] File dialogs appear correctly
- [ ] Success messages appear
- [ ] Error messages appear for invalid files
- [ ] All file operations work with all drawing tools

## Implementation Tips

💡 **Start Simple:** Begin with `__init__`, then `save_file` and `load_file`

💡 **Test Frequently:** Test each method as you implement it

💡 **Error Handling:** Always use try/except for file operations

💡 **PIL Format:** Remember to use "JPEG" (not "JPG") for JPG export

💡 **Safe Int:** Use `_safe_int()` helper for width values in image export

💡 **Check Coordinates:** Always check `len(coords)` before drawing items

## Next Steps

1. Read `src/modules/FILE_MANAGER_GUIDE.md`
2. Open `src/modules/file_manager.py`
3. Start with `__init__` and `save_file`
4. Test it (draw something, save it)
5. Implement `load_file`
6. Test it (load the saved file)
7. Implement export methods
8. Test them (export as PNG and JPG)
9. When done, commit and push your changes

Good luck! You've got this! 💾✨

---

**Questions?** Check the guide files or ask your project leader.
