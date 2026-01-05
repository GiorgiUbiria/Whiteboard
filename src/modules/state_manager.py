#!/usr/bin/env python3
"""
State Manager - Undo/Redo functionality

YOUR TASK: Implement the StateManager class to enable undo/redo functionality.

This module manages the drawing history by saving canvas states. Users can undo
their last actions or redo actions they've undone. This uses a stack-based approach
where states are stored and restored.

IMPORTANT: 
- DO NOT modify base_canvas.py or any other files
- Your implementation should work with the existing canvas system
- Test your implementation by running: python src/main.py
- You'll need to understand stacks (LIFO - Last In First Out)
"""

import copy

class StateManager:
    """
    Manages drawing states for undo/redo functionality
    
    This class uses two stacks:
    - undo_stack: Stores previous states (for undoing)
    - redo_stack: Stores undone states (for redoing)
    - current_state: The current canvas state
    
    When user draws something:
    1. Current state is saved to undo_stack
    2. New state becomes current_state
    3. redo_stack is cleared (can't redo after new action)
    """
    
    def __init__(self, max_states=50):
        """
        Initialize the state manager
        
        TODO:
        1. Store max_states: self.max_states = max_states
        2. Initialize undo_stack as empty list: self.undo_stack = []
        3. Initialize redo_stack as empty list: self.redo_stack = []
        4. Initialize current_state as None: self.current_state = None
        
        HINT: max_states limits how many undo steps we keep (to save memory)
        """
        # TODO: Initialize max_states
        # TODO: Initialize undo_stack
        # TODO: Initialize redo_stack
        # TODO: Initialize current_state
        pass
    
    def save_state(self, canvas):
        """
        Save current canvas state
        
        This is called whenever the user draws something. We save the current
        state so it can be restored later with undo.
        
        TODO:
        1. Get all items from canvas: items = canvas.get_all_items()
        2. Create a deep copy of items: state = {'items': copy.deepcopy(items)}
           (Use copy.deepcopy() to avoid reference issues)
        3. If current_state is not None:
           - Append current_state to undo_stack
           - If undo_stack length > max_states:
             - Remove oldest state: self.undo_stack.pop(0)
        4. Set current_state to the new state
        5. Clear redo_stack: self.redo_stack = []
           (Can't redo after a new action)
        
        HINT: 
        - copy.deepcopy() creates a complete copy, not just a reference
        - We limit undo_stack size to prevent memory issues
        - Clearing redo_stack makes sense: if you draw something new, you can't redo old undos
        """
        # TODO: Get all items from canvas
        # TODO: Create deep copy of items in a state dictionary
        # TODO: If current_state exists, add it to undo_stack
        # TODO: Limit undo_stack size to max_states
        # TODO: Set new state as current_state
        # TODO: Clear redo_stack
        pass
    
    def undo(self, canvas):
        """
        Undo last action
        
        This restores the canvas to the previous state.
        
        TODO:
        1. Check if undo is possible: if not self.undo_stack, return False
        2. If current_state exists:
           - Append current_state to redo_stack (so we can redo it)
        3. Pop the last state from undo_stack: self.current_state = self.undo_stack.pop()
        4. Restore canvas to that state: canvas.restore_items(self.current_state['items'])
        5. Return True
        
        HINT:
        - Stack operations: .pop() removes and returns the last item
        - We save current_state to redo_stack before undoing
        """
        # TODO: Check if undo is possible
        # TODO: If current_state exists, save it to redo_stack
        # TODO: Pop state from undo_stack and set as current_state
        # TODO: Restore canvas to that state
        # TODO: Return True
        pass
    
    def redo(self, canvas):
        """
        Redo last undone action
        
        This restores the canvas to a state that was previously undone.
        
        TODO:
        1. Check if redo is possible: if not self.redo_stack, return False
        2. If current_state exists:
           - Append current_state to undo_stack (so we can undo back to it)
        3. Pop the last state from redo_stack: self.current_state = self.redo_stack.pop()
        4. Restore canvas to that state: canvas.restore_items(self.current_state['items'])
        5. Return True
        
        HINT:
        - This is the reverse of undo
        - We move states between undo_stack and redo_stack
        """
        # TODO: Check if redo is possible
        # TODO: If current_state exists, save it to undo_stack
        # TODO: Pop state from redo_stack and set as current_state
        # TODO: Restore canvas to that state
        # TODO: Return True
        pass
    
    def can_undo(self):
        """
        Check if undo is possible
        
        TODO:
        - Return True if undo_stack has items, False otherwise
        - Use: return len(self.undo_stack) > 0
        """
        # TODO: Check if undo_stack has items
        pass
    
    def can_redo(self):
        """
        Check if redo is possible
        
        TODO:
        - Return True if redo_stack has items, False otherwise
        - Use: return len(self.redo_stack) > 0
        """
        # TODO: Check if redo_stack has items
        pass
    
    def clear(self):
        """
        Clear all states
        
        This is called when canvas is cleared or file is loaded.
        
        TODO:
        1. Clear undo_stack: self.undo_stack = []
        2. Clear redo_stack: self.redo_stack = []
        3. Clear current_state: self.current_state = None
        """
        # TODO: Clear undo_stack
        # TODO: Clear redo_stack
        # TODO: Clear current_state
        pass
