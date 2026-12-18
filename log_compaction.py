#!/usr/bin/env python3
# log_compaction.py
from threading import Thread, Lock

class LogCompaction:
    def __init__(self, raft):
        self.raft = raft
        self.lock = Lock()
        self.state = 'Disabled'

    def start(self):
        if self.state == 'Disabled':
            self.state = 'Enabled'
            self.compaction_thread = Thread(target=self.compact_logs)
            self.compaction_thread.start()

    def handle_message(self, message):
        if self.state == 'Enabled':
            self.compact_logs()

    def compact_logs(self):
        with self.lock:
            print('Log Compaction: Compacting logs')
            self.raft.state_machine.compact_logs()

    def transition_to_leader(self):
        self.raft.log_compaction.state = 'Enabled'
        self.compaction_thread = Thread(target=self.compact_logs)
        self.compaction_thread.start()

    def transition_to_follower(self):
        self.raft.log_compaction.state = 'Disabled'

    def run(self):
        while True:
            time.sleep(1)
            if self.state == 'Enabled':
                self.handle_message({})