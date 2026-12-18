#!/usr/bin/env python3
# raft.py
import time
from threading import Thread, Lock
from state_machine import StateMachine
from leader_election import LeaderElection
from log_compaction import LogCompaction

class Raft:
    def __init__(self, id, nodes, initial_state='Follower', config=None):
        self.id = id
        self.nodes = nodes
        self.state = initial_state
        self.config = config or {'election_timeout_min': 100, 'election_timeout_max': 300, 'heartbeat_timeout': 100}
        self.election_timeout = 0
        self.heartbeat_timeout = 0
        self.lock = Lock()
        self.state_machine = StateMachine()
        self.leader_election = LeaderElection(self)
        self.log_compaction = LogCompaction(self)
        self.start_election_timer()
        self.start_heartbeat_timer()
        self.start_log_compaction_timer()

    def start_election_timer(self):
        self.election_timeout = self.config['election_timeout_min'] + int(time.time() * (self.config['election_timeout_max'] - self.config['election_timeout_min']) / 1000000)

    def start_heartbeat_timer(self):
        self.heartbeat_timeout = self.config['heartbeat_timeout']

    def start_log_compaction_timer(self):
        self.log_compaction.start()

    def handle_message(self, message):
        if self.state == 'Leader':
            self.state_machine.process_message(message)
        if self.state == 'Follower':
            self.log_compaction.handle_message(message)
        if self.state == 'Candidate':
            self.leader_election.handle_message(message)

    def transition_to_leader(self):
        self.state = 'Leader'
        self.lock.release()
        self.log_compaction.transition_to_leader()
        self.log_compaction.start()
        self.start_heartbeat_timer()

    def transition_to_follower(self):
        self.state = 'Follower'
        self.lock.acquire()
        self.log_compaction.transition_to_follower()
        self.start_election_timer()

    def transition_to_candidate(self):
        self.state = 'Candidate'
        self.lock.release()
        self.leader_election.transition_to_candidate()
        self.start_election_timer()

    def run(self):
        while True:
            time.sleep(1)
            if self.state == 'Leader':
                self.handle_message({})
            if self.state == 'Follower':
                self.handle_message({})
            if self.state == 'Candidate':
                self.handle_message({})