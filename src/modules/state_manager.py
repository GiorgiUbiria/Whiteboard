#!/usr/bin/env python3
"""State Manager - Undo/Redo functionality"""

import copy

class StateManager:
    """Manages drawing states for undo/redo functionality"""
    
    def __init__(self, max_states=50):
        self.max_states = max_states
        self.undo_stack = []
        self.redo_stack = []
        self.current_state = None
    
    def save_state(self, canvas):
        """Save current canvas state"""
        items = canvas.get_all_items()
        state = {'items': copy.deepcopy(items)}
        
        if self.current_state is not None:
            self.undo_stack.append(self.current_state)
            if len(self.undo_stack) > self.max_states:
                self.undo_stack.pop(0)
        
        self.current_state = state
        self.redo_stack = []
    
    def undo(self, canvas):
        """Undo last action"""
        if not self.undo_stack:
            return False
        
        if self.current_state:
            self.redo_stack.append(self.current_state)
        
        self.current_state = self.undo_stack.pop()
        canvas.restore_items(self.current_state['items'])
        return True
    
    def redo(self, canvas):
        """Redo last undone action"""
        if not self.redo_stack:
            return False
        
        if self.current_state:
            self.undo_stack.append(self.current_state)
        
        self.current_state = self.redo_stack.pop()
        canvas.restore_items(self.current_state['items'])
        return True
    
    def can_undo(self):
        """Check if undo is possible"""
        return len(self.undo_stack) > 0
    
    def can_redo(self):
        """Check if redo is possible"""
        return len(self.redo_stack) > 0
    
    def clear(self):
        """Clear all states"""
        self.undo_stack = []
        self.redo_stack = []
        self.current_state = None
