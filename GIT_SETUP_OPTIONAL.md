# Git Setup for Optional Modules

## Branch Strategy

### Main Branch
- Contains the **fully working application** with all modules implemented
- This is the reference/complete version
- Team members can refer to this for guidance

### Team Member Branches
- Each team member has their own branch (named after them)
- Contains **only their module** as a template with TODOs
- All other modules are empty/removed
- App still works, just without other features

## Setup Steps

### Step 1: Initial Commit (Main Branch)

```bash
# On main branch
git add .
git commit -m "Initial commit: Working whiteboard with all modules"
git push origin main
```

### Step 2: Create Team Member Branches

For each team member, create a branch with only their module:

```bash
# Branch for Member 1 (Canvas Core - but this is base, so maybe skip)
# Actually, base_canvas.py is always there, so we skip this

# Branch for Member 2 (Pen Tool)
git checkout -b member-2-pen-tool
# Keep: src/modules/pen_tool.py (with TODOs)
# Remove/empty: other tool modules
# Keep: base files (base_app.py, base_canvas.py, module_registry.py)
git add .
git commit -m "Branch for Pen Tool module - template ready"
git push origin member-2-pen-tool

# Branch for Member 3 (Shape Tools)
git checkout main
git checkout -b member-3-shape-tools
# Keep: src/modules/shape_tools.py (with TODOs)
# Remove/empty: other tool modules
# Keep: base files
git add .
git commit -m "Branch for Shape Tools module - template ready"
git push origin member-3-shape-tools

# Branch for Member 4 (Eraser Tool)
git checkout main
git checkout -b member-4-eraser-tool
# Keep: src/modules/eraser_tool.py (with TODOs)
# Remove/empty: other tool modules
# Keep: base files
git add .
git commit -m "Branch for Eraser Tool module - template ready"
git push origin member-4-eraser-tool

# Branch for Member 5 (Text Tool)
git checkout main
git checkout -b member-5-text-tool
# Keep: src/modules/text_tool.py (with TODOs)
# Remove/empty: other tool modules
# Keep: base files
git add .
git commit -m "Branch for Text Tool module - template ready"
git push origin member-5-text-tool

# Branch for Member 6 (Toolbar UI)
git checkout main
git checkout -b member-6-toolbar-ui
# Keep: src/modules/toolbar_ui.py (with TODOs)
# Remove/empty: other modules (but keep base)
# Keep: base files
git add .
git commit -m "Branch for Toolbar UI module - template ready"
git push origin member-6-toolbar-ui

# Branch for Member 7 (State Manager)
git checkout main
git checkout -b member-7-state-manager
# Keep: src/modules/state_manager.py (with TODOs)
# Remove/empty: other modules
# Keep: base files
git add .
git commit -m "Branch for State Manager module - template ready"
git push origin member-7-state-manager

# Branch for Member 8 (File Manager)
git checkout main
git checkout -b member-8-file-manager
# Keep: src/modules/file_manager.py (with TODOs)
# Remove/empty: other modules
# Keep: base files
git add .
git commit -m "Branch for File Manager module - template ready"
git push origin member-8-file-manager
```

### Step 3: Empty Other Modules on Each Branch

For each branch, create a script to empty other modules:

```bash
# Example for member-2-pen-tool branch
git checkout member-2-pen-tool

# Empty other tool modules (keep structure, remove implementation)
# This way the app still works, just without those features
```

Actually, better approach: **Keep module files but make them empty stubs** that don't break the app.

## Better Approach: Empty Module Stubs

Instead of removing modules, create empty stubs that don't break:

### For Tool Modules (Pen, Shapes, Eraser, Text)

Create empty stub:
```python
# src/modules/pen_tool.py (on other branches, empty this)
from base_tool import BaseTool

class PenTool(BaseTool):
    def __init__(self, canvas):
        super().__init__(canvas)
        # Empty - to be implemented
    
    def on_click(self, event):
        pass  # Empty
    
    def on_drag(self, event):
        pass  # Empty
    
    def on_release(self, event):
        pass  # Empty
```

### For Toolbar UI

```python
# src/modules/toolbar_ui.py (on other branches, empty this)
import tkinter as tk

class Toolbar(tk.Frame):
    def __init__(self, parent, canvas, state_manager=None):
        super().__init__(parent, width=200, bg="#f0f0f0")
        # Empty toolbar - just a frame
        label = tk.Label(self, text="Toolbar\n(Not Implemented)", bg="#f0f0f0")
        label.pack(pady=50)
```

### For State Manager

```python
# src/modules/state_manager.py (on other branches, empty this)
class StateManager:
    def __init__(self):
        pass  # Empty
    
    def save_state(self, canvas):
        pass  # Empty - no undo/redo
    
    def undo(self, canvas):
        pass  # Empty
    
    def redo(self, canvas):
        pass  # Empty
```

### For File Manager

```python
# src/modules/file_manager.py (on other branches, empty this)
class FileManager:
    def __init__(self, canvas, root):
        pass  # Empty
    
    def save_file(self, filename=None):
        pass  # Empty - no save
    
    def load_file(self, filename=None):
        pass  # Empty - no load
    
    def export_png(self, filename=None):
        pass  # Empty
    
    def export_jpg(self, filename=None):
        pass  # Empty
```

## Script to Prepare Branches

Create a script to automate branch preparation:

```bash
#!/bin/bash
# prepare_branches.sh

# List of modules and their branches
declare -A modules=(
    ["pen_tool"]="member-2-pen-tool"
    ["shape_tools"]="member-3-shape-tools"
    ["eraser_tool"]="member-4-eraser-tool"
    ["text_tool"]="member-5-text-tool"
    ["toolbar_ui"]="member-6-toolbar-ui"
    ["state_manager"]="member-7-state-manager"
    ["file_manager"]="member-8-file-manager"
)

# For each module, create branch and empty others
for module in "${!modules[@]}"; do
    branch="${modules[$module]}"
    echo "Preparing branch: $branch for module: $module"
    
    git checkout -b "$branch" main
    
    # Keep the target module, empty others
    # (Implementation: create empty stubs for other modules)
    
    git add .
    git commit -m "Branch for $module - other modules are stubs"
    git push origin "$branch"
    
    git checkout main
done
```

## Team Member Workflow

1. **Clone repository**
2. **Checkout their branch**: `git checkout member-X-module-name`
3. **Work on their module**: Implement the TODO items
4. **Test**: App should work with just their module
5. **Commit**: `git add . && git commit -m "Implemented module"`
6. **Push**: `git push origin member-X-module-name`

## Integration (After All Modules Done)

1. **Merge all branches to main**:
```bash
git checkout main
git merge member-2-pen-tool
git merge member-3-shape-tools
# ... etc for all branches
```

2. **Test complete application**
3. **Resolve any conflicts**
4. **Final commit**

## Benefits of This Approach

✅ **App always works** - Even with 0 modules implemented  
✅ **Independent work** - Each person works on their branch  
✅ **No conflicts** - Modules don't depend on each other  
✅ **Easy testing** - Test your module alone  
✅ **Reference available** - Main branch has working version  
✅ **Simple integration** - Just merge branches when done
