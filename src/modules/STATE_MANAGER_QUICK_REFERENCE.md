# State Manager - Quick Reference Card

## Your Task
Implement the `StateManager` class in `state_manager.py` to enable undo/redo functionality.

## File to Edit
- `src/modules/state_manager.py` - **ONLY EDIT THIS FILE**

## Key Concepts

### Stack (LIFO - Last In First Out)
```python
stack = []
stack.append(item)  # Add to end
item = stack.pop()  # Remove from end
```

### Deep Copy
```python
import copy
new_list = copy.deepcopy(old_list)  # Independent copy
```

## Methods to Implement

### 1. `__init__(self, max_states=50)`
```python
self.max_states = max_states
self.undo_stack = []
self.redo_stack = []
self.current_state = None
```

### 2. `save_state(self, canvas)`
```python
items = canvas.get_all_items()
state = {'items': copy.deepcopy(items)}

if self.current_state is not None:
    self.undo_stack.append(self.current_state)
    if len(self.undo_stack) > self.max_states:
        self.undo_stack.pop(0)

self.current_state = state
self.redo_stack = []
```

### 3. `undo(self, canvas)`
```python
if not self.undo_stack:
    return False

if self.current_state:
    self.redo_stack.append(self.current_state)

self.current_state = self.undo_stack.pop()
canvas.restore_items(self.current_state['items'])
return True
```

### 4. `redo(self, canvas)`
```python
if not self.redo_stack:
    return False

if self.current_state:
    self.undo_stack.append(self.current_state)

self.current_state = self.redo_stack.pop()
canvas.restore_items(self.current_state['items'])
return True
```

### 5. `can_undo(self)`
```python
return len(self.undo_stack) > 0
```

### 6. `can_redo(self)`
```python
return len(self.redo_stack) > 0
```

### 7. `clear(self)`
```python
self.undo_stack = []
self.redo_stack = []
self.current_state = None
```

## Stack Operations

- **append(item)** - Add to end of list
- **pop()** - Remove from end of list (returns item)
- **pop(0)** - Remove from beginning of list
- **len(list)** - Get length of list

## Canvas Methods

- `canvas.get_all_items()` - Get all items on canvas
- `canvas.restore_items(items)` - Restore items to canvas

## Flow Diagram

### Save State
```
Current → Undo Stack
New → Current
Clear Redo Stack
```

### Undo
```
Current → Redo Stack
Undo Stack → Current
Restore Canvas
```

### Redo
```
Current → Undo Stack
Redo Stack → Current
Restore Canvas
```

## Testing

```bash
python src/main.py
```

1. Draw something
2. Draw something else
3. Click Undo (last thing disappears)
4. Click Undo again (first thing disappears)
5. Click Redo (first thing reappears)
6. Click Redo again (last thing reappears)

## Common Mistakes

❌ Using regular copy instead of deepcopy  
❌ Not clearing redo_stack in save_state  
❌ Not saving current_state before undo/redo  
❌ Using wrong stack (undo vs redo)  
❌ Not checking if stack is empty

## Full Guide
See `STATE_MANAGER_GUIDE.md` for detailed explanations and troubleshooting.
