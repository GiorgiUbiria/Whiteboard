# Welcome, Krishna! 👋

## Your Assignment: Text Tool Module

You've been assigned to implement the **Text Tool** - the functionality that allows users to add text to the canvas by double-clicking.

## What's Been Set Up For You

✅ **Your branch is ready:** `Krishnaa4388@gmail.com`  
✅ **Template created:** `src/modules/text_tool.py` with TODO comments  
✅ **Guide documents:** Detailed instructions and quick reference  
✅ **All other modules:** Fully functional and ready to use

## Files You Need to Know About

### 📝 Files to Edit (YOUR WORK)
- **`src/modules/text_tool.py`** - This is the ONLY file you need to edit
  - Contains TODO comments showing exactly what to implement
  - Has detailed explanations for each method
  - **Important:** This tool uses `on_double_click()` instead of `on_click()`

### 📚 Help Files (READ THESE)
- **`src/modules/TEXT_TOOL_GUIDE.md`** - Complete step-by-step guide
- **`src/modules/TEXT_TOOL_QUICK_REFERENCE.md`** - Quick code snippets

### 🔍 Reference Files (DON'T EDIT)
- **`src/modules/base_tool.py`** - Base class (understand it, don't change it)
- **`src/base_canvas.py`** - Canvas widget (already works)
- All other module files - Already implemented by your teammates

## Getting Started

### Step 1: Understand Your Task
Read `src/modules/TEXT_TOOL_GUIDE.md` - it explains everything you need to know about dialogs and text creation.

### Step 2: Open the File
Open `src/modules/text_tool.py` in your code editor.

### Step 3: Implement the Methods
Replace the TODO comments with your code. The guide shows you exactly what to do.

### Step 4: Test Your Work
```bash
python src/main.py
```

**Important:** Select the Text Tool, then **double-click** (not single click!) on the canvas to test!

## What the Text Tool Should Do

When implemented correctly, the text tool will:
- ✅ Show a dialog when user double-clicks on the canvas
- ✅ Allow users to enter text in the dialog
- ✅ Create text at the double-click location
- ✅ Use the selected color from the toolbar
- ✅ Use a readable font size
- ✅ Work with all other features (undo/redo, save/load, etc.)

## Current Status

- ✅ Application runs (but text tool doesn't work yet - that's your job!)
- ✅ All other tools work (pen, eraser, shapes, etc.)
- ✅ Toolbar works (color picker, brush size, etc.)
- ✅ File operations work (save, load, export)
- ✅ Undo/Redo works

## Key Concepts You'll Learn

### 1. Dialog Windows
You'll learn how to show a dialog to get input from the user using `simpledialog.askstring()`.

### 2. Text Creation
You'll learn how to create text items on the canvas using `create_text()`.

### 3. Double-Click Events
Unlike other tools, this one uses double-click instead of single click.

## Need Help?

1. **Read the guide:** `src/modules/TEXT_TOOL_GUIDE.md` has detailed explanations
2. **Check the quick reference:** `src/modules/TEXT_TOOL_QUICK_REFERENCE.md` has code snippets
3. **Look at other tools:** Check `src/modules/pen_tool.py` for similar patterns (though it uses `on_click()`)
4. **Test incrementally:** Implement the dialog first, then add text creation
5. **Remember:** It's **double-click**, not single click!

## Important Notes

⚠️ **DO NOT modify:**
- `base_tool.py`
- `base_canvas.py`
- Any other module files
- Files outside the `src/modules/` directory

✅ **DO:**
- Edit only `text_tool.py`
- Test your code frequently
- **Double-click** to test (not single click!)
- Ask questions if you're stuck
- Commit your work when done

## Testing Checklist

Before you're done, make sure:
- [ ] Application runs without errors
- [ ] Dialog appears when you double-click
- [ ] Text appears at the click location
- [ ] Text uses the selected color
- [ ] Text is readable (good font size)
- [ ] Multiple text items can be added
- [ ] Clicking Cancel doesn't create text
- [ ] Text tool works with undo/redo
- [ ] Text tool works with save/load

## Important Reminders

🔴 **CRITICAL:** This tool uses `on_double_click()` - you must **double-click**, not single click!

🔴 **CRITICAL:** Don't forget to import `simpledialog` at the top of the file!

🔴 **CRITICAL:** Check `if text:` before creating text (handles Cancel and empty input)

## Next Steps

1. Read `src/modules/TEXT_TOOL_GUIDE.md`
2. Open `src/modules/text_tool.py`
3. Start implementing!
4. Test as you go (remember: **double-click**!)
5. When done, commit and push your changes

Good luck! You've got this! 📝✨

---

**Questions?** Check the guide files or ask your project leader.
