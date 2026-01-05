# Welcome, Subrahmanya! 👋

## Your Assignment: Shape Tools Module

You've been assigned to implement the **Shape Tools** - three tools that allow users to draw rectangles, circles, and lines on the whiteboard.

## What's Been Set Up For You

✅ **Your branch is ready:** `smsugguna19@gmail.com`  
✅ **Template created:** `src/modules/shape_tools.py` with TODO comments  
✅ **Guide documents:** Detailed instructions and quick reference  
✅ **All other modules:** Fully functional and ready to use

## Files You Need to Know About

### 📝 Files to Edit (YOUR WORK)
- **`src/modules/shape_tools.py`** - This is the ONLY file you need to edit
  - Contains THREE classes: RectangleTool, CircleTool, LineTool
  - Each has TODO comments showing exactly what to implement
  - All three follow the same pattern - implement one, then replicate!

### 📚 Help Files (READ THESE)
- **`src/modules/SHAPE_TOOLS_GUIDE.md`** - Complete step-by-step guide
- **`src/modules/SHAPE_TOOLS_QUICK_REFERENCE.md`** - Quick code snippets

### 🔍 Reference Files (DON'T EDIT)
- **`src/modules/base_tool.py`** - Base class (understand it, don't change it)
- **`src/base_canvas.py`** - Canvas widget (already works)
- All other module files - Already implemented by your teammates

## Getting Started

### Step 1: Understand Your Task
Read `src/modules/SHAPE_TOOLS_GUIDE.md` - it explains the pattern that all three tools follow.

### Step 2: Open the File
Open `src/modules/shape_tools.py` in your code editor.

### Step 3: Implement One Tool at a Time
**Recommended order:**
1. **LineTool** (simplest - no fill)
2. **RectangleTool** (adds fill support)
3. **CircleTool** (same as rectangle, just different shape)

### Step 4: Test Your Work
```bash
python src/main.py
```

Test each tool as you implement it!

## What the Shape Tools Should Do

When implemented correctly, the shape tools will:
- ✅ Allow users to draw rectangles by clicking and dragging
- ✅ Allow users to draw circles/ovals by clicking and dragging
- ✅ Allow users to draw straight lines by clicking and dragging
- ✅ Use the selected color and brush size
- ✅ Support fill color when "Fill Shapes" is enabled
- ✅ Shapes stretch correctly as the user drags
- ✅ Work with all other features (undo/redo, save/load, etc.)

## Current Status

- ✅ Application runs (but shape tools don't work yet - that's your job!)
- ✅ All other tools work (pen, eraser, text, etc.)
- ✅ Toolbar works (color picker, brush size, fill toggle, etc.)
- ✅ File operations work (save, load, export)
- ✅ Undo/Redo works

## Key Concepts You'll Learn

### 1. Creating Shapes
You'll learn how to create different shapes using:
- `create_rectangle()` for rectangles
- `create_oval()` for circles/ovals
- `create_line()` for lines

### 2. Updating Shapes
You'll learn how to update shape coordinates using `coords()` as the user drags.

### 3. Fill vs Outline
You'll learn the difference between outline (border) and fill (interior) colors.

## Need Help?

1. **Read the guide:** `src/modules/SHAPE_TOOLS_GUIDE.md` has detailed explanations
2. **Check the quick reference:** `src/modules/SHAPE_TOOLS_QUICK_REFERENCE.md` has code snippets
3. **Look at other tools:** Check `src/modules/pen_tool.py` for similar patterns
4. **Test incrementally:** Implement one tool at a time and test it
5. **Copy and modify:** Once one tool works, the others follow the same pattern!

## Important Notes

⚠️ **DO NOT modify:**
- `base_tool.py`
- `base_canvas.py`
- Any other module files
- Files outside the `src/modules/` directory

✅ **DO:**
- Edit only `shape_tools.py`
- Implement one tool at a time
- Test each tool as you complete it
- Ask questions if you're stuck
- Commit your work when done

## Testing Checklist

Before you're done, make sure:
- [ ] Application runs without errors
- [ ] Rectangle tool works (click and drag to draw)
- [ ] Circle tool works (click and drag to draw)
- [ ] Line tool works (click and drag to draw)
- [ ] Shapes use the selected color
- [ ] Shapes use the selected brush size
- [ ] Fill works when "Fill Shapes" is enabled
- [ ] Shapes stretch correctly as you drag
- [ ] Each new click starts a new shape
- [ ] All tools work with undo/redo
- [ ] All tools work with save/load

## Implementation Tips

💡 **Start Simple:** Begin with LineTool - it's the simplest (no fill to worry about)

💡 **Replicate Pattern:** Once LineTool works, RectangleTool and CircleTool follow the same pattern

💡 **Test Frequently:** Test each tool as you implement it, don't wait until the end

💡 **Fill Handling:** Remember to use `self.canvas.fill_color or ''` to handle None values

## Next Steps

1. Read `src/modules/SHAPE_TOOLS_GUIDE.md`
2. Open `src/modules/shape_tools.py`
3. Start with LineTool
4. Test it
5. Move to RectangleTool
6. Test it
7. Move to CircleTool
8. Test it
9. When all done, commit and push your changes

Good luck! You've got this! 🎨✨

---

**Questions?** Check the guide files or ask your project leader.
