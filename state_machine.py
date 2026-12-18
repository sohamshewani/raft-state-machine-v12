#!/usr/bin/env python3
# state_machine.py
from threading import Thread, Lock

class StateMachine:
    def __init__(self):
        self.lock = Lock()
        self.current_state = None
        self.state_history = []

    def process_message(self, message):
        with self.lock:
            self.current_state = message['state']
            self.state_history.append(self.current_state)
            print(f'State Machine: Transitioned to {self.current_state}')

    def get_current_state(self):
        return self.current_state

    def get_state_history(self):
        return self.state_history
