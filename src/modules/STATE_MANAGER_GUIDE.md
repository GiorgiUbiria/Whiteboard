# State Manager Implementation Guide

**Assigned to:** Anzhelika Musayelyan  
**Module:** `state_manager.py`  
**Difficulty:** Intermediate

## Overview

Your task is to implement the **State Manager** - a system that enables undo/redo functionality by saving and restoring canvas states. This uses a stack-based approach to manage drawing history.

## What You Need to Know

### 1. Understanding Stacks

A stack is a data structure that follows **LIFO** (Last In First Out) principle:
- Items are added to the top (push/append)
- Items are removed from the top (pop)
- Like a stack of plates - you add/remove from the top

```python
stack = []
stack.append(1)  # [1]
stack.append(2)  # [1, 2]
stack.append(3)  # [1, 2, 3]
item = stack.pop()  # Returns 3, stack is now [1, 2]
```

### 2. Deep Copy vs Shallow Copy

**Shallow Copy** (regular assignment):
```python
list1 = [1, 2, 3]
list2 = list1  # Both point to same list
list2.append(4)
# list1 is also [1, 2, 3, 4] - they're the same!
```

**Deep Copy** (complete copy):
```python
import copy
list1 = [1, 2, 3]
list2 = copy.deepcopy(list1)  # Completely separate copy
list2.append(4)
# list1 is still [1, 2, 3] - they're independent!
```

**Why deep copy?** We need independent copies of canvas states, not references to the same data.

### 3. How Undo/Redo Works

The state manager uses two stacks:

- **undo_stack**: Stores previous states (for undoing)
- **redo_stack**: Stores undone states (for redoing)
- **current_state**: The current canvas state

**When user draws:**
1. Current state → saved to undo_stack
2. New state → becomes current_state
3. redo_stack → cleared (can't redo after new action)

**When user undoes:**
1. Current state → saved to redo_stack
2. Last state from undo_stack → becomes current_state
3. Canvas → restored to that state

**When user redoes:**
1. Current state → saved to undo_stack
2. Last state from redo_stack → becomes current_state
3. Canvas → restored to that state

## Step-by-Step Implementation

### Step 1: Initialize (`__init__`)

```python
def __init__(self, max_states=50):
    self.max_states = max_states
    self.undo_stack = []
    self.redo_stack = []
    self.current_state = None
```

**Why?**
- `max_states` limits history size (saves memory)
- `undo_stack` stores states we can undo to
- `redo_stack` stores states we can redo to
- `current_state` is the current canvas state

### Step 2: Save State (`save_state`)

```python
def save_state(self, canvas):
    # Get all items from canvas
    items = canvas.get_all_items()
    
    # Create deep copy (independent copy)
    state = {'items': copy.deepcopy(items)}
    
    # If we have a current state, save it to undo stack
    if self.current_state is not None:
        self.undo_stack.append(self.current_state)
        
        # Limit stack size
        if len(self.undo_stack) > self.max_states:
            self.undo_stack.pop(0)  # Remove oldest
    
    # Set new state as current
    self.current_state = state
    
    # Clear redo stack (can't redo after new action)
    self.redo_stack = []
```

**Why?**
- We get all canvas items
- We deep copy them (so changes don't affect saved state)
- We save current state to undo stack before replacing it
- We limit undo stack size to prevent memory issues
- We clear redo stack because new action invalidates previous redos

### Step 3: Undo (`undo`)

```python
def undo(self, canvas):
    # Check if undo is possible
    if not self.undo_stack:
        return False
    
    # Save current state to redo stack
    if self.current_state:
        self.redo_stack.append(self.current_state)
    
    # Get previous state from undo stack
    self.current_state = self.undo_stack.pop()
    
    # Restore canvas to that state
    canvas.restore_items(self.current_state['items'])
    
    return True
```

**Why?**
- We check if there are states to undo to
- We save current state to redo stack (so we can redo)
- We pop the last state from undo stack (LIFO)
- We restore canvas to that state
- We return True to indicate success

### Step 4: Redo (`redo`)

```python
def redo(self, canvas):
    # Check if redo is possible
    if not self.redo_stack:
        return False
    
    # Save current state to undo stack
    if self.current_state:
        self.undo_stack.append(self.current_state)
    
    # Get undone state from redo stack
    self.current_state = self.redo_stack.pop()
    
    # Restore canvas to that state
    canvas.restore_items(self.current_state['items'])
    
    return True
```

**Why?**
- This is the reverse of undo
- We move states between stacks
- We restore the canvas to the undone state

### Step 5: Check Methods (`can_undo`, `can_redo`)

```python
def can_undo(self):
    return len(self.undo_stack) > 0

def can_redo(self):
    return len(self.redo_stack) > 0
```

**Why?** These methods let the UI check if buttons should be enabled.

### Step 6: Clear (`clear`)

```python
def clear(self):
    self.undo_stack = []
    self.redo_stack = []
    self.current_state = None
```

**Why?** When canvas is cleared or file is loaded, we reset all history.

## Understanding the Flow

### Drawing Something New

```
Before: current_state = State A
        undo_stack = [State 1, State 2]
        redo_stack = []

User draws something...

After:  current_state = State B (new)
        undo_stack = [State 1, State 2, State A]
        redo_stack = [] (cleared)
```

### Undoing

```
Before: current_state = State B
        undo_stack = [State 1, State 2, State A]
        redo_stack = []

User clicks Undo...

After:  current_state = State A
        undo_stack = [State 1, State 2]
        redo_stack = [State B]
```

### Redoing

```
Before: current_state = State A
        undo_stack = [State 1, State 2]
        redo_stack = [State B]

User clicks Redo...

After:  current_state = State B
        undo_stack = [State 1, State 2, State A]
        redo_stack = []
```

## Complete Example

Here's what the complete implementation looks like:

```python
import copy

class StateManager:
    def __init__(self, max_states=50):
        self.max_states = max_states
        self.undo_stack = []
        self.redo_stack = []
        self.current_state = None
    
    def save_state(self, canvas):
        items = canvas.get_all_items()
        state = {'items': copy.deepcopy(items)}
        
        if self.current_state is not None:
            self.undo_stack.append(self.current_state)
            if len(self.undo_stack) > self.max_states:
                self.undo_stack.pop(0)
        
        self.current_state = state
        self.redo_stack = []
    
    def undo(self, canvas):
        if not self.undo_stack:
            return False
        
        if self.current_state:
            self.redo_stack.append(self.current_state)
        
        self.current_state = self.undo_stack.pop()
        canvas.restore_items(self.current_state['items'])
        return True
    
    def redo(self, canvas):
        if not self.redo_stack:
            return False
        
        if self.current_state:
            self.undo_stack.append(self.current_state)
        
        self.current_state = self.redo_stack.pop()
        canvas.restore_items(self.current_state['items'])
        return True
    
    def can_undo(self):
        return len(self.undo_stack) > 0
    
    def can_redo(self):
        return len(self.redo_stack) > 0
    
    def clear(self):
        self.undo_stack = []
        self.redo_stack = []
        self.current_state = None
```

## Testing Your Implementation

1. **Run the application:**
   ```bash
   python src/main.py
   ```

2. **Test undo/redo:**
   - Draw something (e.g., a line)
   - Draw something else (e.g., a circle)
   - Click Undo - circle should disappear
   - Click Undo again - line should disappear
   - Click Redo - line should reappear
   - Click Redo again - circle should reappear
   - Draw something new - Redo should be disabled

3. **What to check:**
   - ✅ Undo removes last action
   - ✅ Multiple undos work
   - ✅ Redo restores undone actions
   - ✅ Multiple redos work
   - ✅ Drawing something new clears redo stack
   - ✅ Undo/Redo buttons work from toolbar
   - ✅ Keyboard shortcuts work (Ctrl+Z, Ctrl+Y)

## Common Issues and Solutions

### Issue: Undo doesn't work
**Solution:** Make sure you're calling `save_state()` after drawing operations. Check that `undo_stack` has items.

### Issue: Changes affect saved states
**Solution:** Use `copy.deepcopy()` instead of regular assignment. This creates independent copies.

### Issue: Redo doesn't work after drawing
**Solution:** Make sure you're clearing `redo_stack` in `save_state()` when a new action occurs.

### Issue: Too many states in memory
**Solution:** Check that you're limiting `undo_stack` size to `max_states` by removing oldest items.

### Issue: Can't undo after redo
**Solution:** Make sure you're saving current state to `undo_stack` before redoing.

## Understanding Stack Operations

### Append (Add to end)
```python
stack = [1, 2]
stack.append(3)  # [1, 2, 3]
```

### Pop (Remove from end)
```python
stack = [1, 2, 3]
item = stack.pop()  # Returns 3, stack is [1, 2]
```

### Pop(0) (Remove from beginning)
```python
stack = [1, 2, 3]
item = stack.pop(0)  # Returns 1, stack is [2, 3]
```

## Resources

### Python Documentation
- [copy.deepcopy](https://docs.python.org/3/library/copy.html#copy.deepcopy)
- [List Methods](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)

### Learning Resources
- [Stack Data Structure](https://en.wikipedia.org/wiki/Stack_(abstract_data_type))
- [Python Lists Tutorial](https://docs.python.org/3/tutorial/introduction.html#lists)

## Need Help?

If you get stuck:
1. Review stack operations (append, pop)
2. Understand deep copy vs shallow copy
3. Trace through the undo/redo flow step by step
4. Test with simple cases (one undo, one redo)
5. Check that states are independent (use deepcopy)

## Success Criteria

Your implementation is complete when:
- ✅ Undo removes the last action
- ✅ Multiple undos work correctly
- ✅ Redo restores undone actions
- ✅ Multiple redos work correctly
- ✅ Drawing something new clears redo stack
- ✅ States are independent (deep copy works)
- ✅ Undo stack size is limited
- ✅ The application runs without errors
- ✅ Undo/Redo work with all drawing tools

Good luck! 🔄✨
