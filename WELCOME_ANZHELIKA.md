# Welcome, Anzhelika! 👋

## Your Assignment: State Manager Module

You've been assigned to implement the **State Manager** - the system that enables undo/redo functionality by saving and restoring canvas states.

## What's Been Set Up For You

✅ **Your branch is ready:** `anzhelika.musayelyan@gmail.com`  
✅ **Template created:** `src/modules/state_manager.py` with TODO comments  
✅ **Guide documents:** Detailed instructions and quick reference  
✅ **All other modules:** Fully functional and ready to use

## Files You Need to Know About

### 📝 Files to Edit (YOUR WORK)
- **`src/modules/state_manager.py`** - This is the ONLY file you need to edit
  - Contains the StateManager class with TODO comments
  - Has detailed explanations for each method
  - Uses stack-based approach for undo/redo

### 📚 Help Files (READ THESE)
- **`src/modules/STATE_MANAGER_GUIDE.md`** - Complete step-by-step guide
- **`src/modules/STATE_MANAGER_QUICK_REFERENCE.md`** - Quick code snippets

### 🔍 Reference Files (DON'T EDIT)
- **`src/base_canvas.py`** - Canvas widget (already works)
- **`src/base_app.py`** - Application class (already works)
- All other module files - Already implemented by your teammates

## Getting Started

### Step 1: Understand Your Task
Read `src/modules/STATE_MANAGER_GUIDE.md` - it explains stacks, deep copying, and the undo/redo flow.

### Step 2: Open the File
Open `src/modules/state_manager.py` in your code editor.

### Step 3: Implement the Methods
Replace the TODO comments with your code. The guide shows you exactly what to do.

### Step 4: Test Your Work
```bash
python src/main.py
```

Draw something, then test undo/redo!

## What the State Manager Should Do

When implemented correctly, the state manager will:
- ✅ Save canvas states when user draws
- ✅ Allow users to undo their last actions
- ✅ Allow users to redo actions they've undone
- ✅ Limit undo history to save memory
- ✅ Clear redo stack when new actions occur
- ✅ Work with all drawing tools
- ✅ Work with keyboard shortcuts (Ctrl+Z, Ctrl+Y)

## Current Status

- ✅ Application runs (but undo/redo doesn't work yet - that's your job!)
- ✅ All drawing tools work (pen, eraser, shapes, text)
- ✅ Toolbar works (undo/redo buttons are there)
- ✅ Canvas works (get_all_items, restore_items methods exist)
- ✅ File operations work (save, load, export)

## Key Concepts You'll Learn

### 1. Stack Data Structure
You'll learn about stacks (LIFO - Last In First Out) and how they're used for undo/redo.

### 2. Deep Copying
You'll learn why `copy.deepcopy()` is essential to create independent copies of data.

### 3. State Management
You'll learn how to save and restore application states.

## Need Help?

1. **Read the guide:** `src/modules/STATE_MANAGER_GUIDE.md` has detailed explanations
2. **Check the quick reference:** `src/modules/STATE_MANAGER_QUICK_REFERENCE.md` has code snippets
3. **Understand stacks:** Review stack operations (append, pop)
4. **Test incrementally:** Implement one method at a time and test it
5. **Trace the flow:** Draw diagrams of how states move between stacks

## Important Notes

⚠️ **DO NOT modify:**
- `base_canvas.py`
- `base_app.py`
- Any other module files
- Files outside the `src/modules/` directory

✅ **DO:**
- Edit only `state_manager.py`
- Use `copy.deepcopy()` for state copying
- Test your code frequently
- Ask questions if you're stuck
- Commit your work when done

## Critical: Deep Copy

**ALWAYS use `copy.deepcopy()` when saving states!**

```python
# WRONG - creates reference, not copy
state = {'items': items}

# CORRECT - creates independent copy
state = {'items': copy.deepcopy(items)}
```

Without deep copy, all states will reference the same data and changes will affect all of them!

## Testing Checklist

Before you're done, make sure:
- [ ] Application runs without errors
- [ ] Drawing something saves a state
- [ ] Undo removes the last action
- [ ] Multiple undos work correctly
- [ ] Redo restores undone actions
- [ ] Multiple redos work correctly
- [ ] Drawing something new clears redo stack
- [ ] Undo/Redo buttons work from toolbar
- [ ] Keyboard shortcuts work (Ctrl+Z, Ctrl+Y)
- [ ] States are independent (deep copy works)

## Implementation Tips

💡 **Understand Stacks:** Review how stacks work (LIFO principle)

💡 **Deep Copy:** Always use `copy.deepcopy()` - this is critical!

💡 **Trace the Flow:** Draw out how states move between stacks

💡 **Test Step by Step:** Implement one method at a time and test it

💡 **Check Edge Cases:** What happens when undo_stack is empty? When redo_stack is empty?

## Next Steps

1. Read `src/modules/STATE_MANAGER_GUIDE.md`
2. Open `src/modules/state_manager.py`
3. Start with `__init__` and `save_state`
4. Test it (draw something, check if state is saved)
5. Implement `undo` and `redo`
6. Test them
7. Implement `can_undo`, `can_redo`, and `clear`
8. Test everything
9. When done, commit and push your changes

Good luck! You've got this! 🔄✨

---

**Questions?** Check the guide files or ask your project leader.
