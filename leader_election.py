#!/usr/bin/env python3
# leader_election.py
from threading import Thread, Lock

class LeaderElection:
    def __init__(self, raft):
        self.raft = raft
        self.lock = Lock()
        self.state = 'Follower'

    def handle_message(self, message):
        if self.state == 'Follower':
            self.transition_to_candidate()
        if self.state == 'Candidate':
            self.handle_vote_request(message)

    def handle_vote_request(self, message):
        if message['vote_granted']:
            self.transition_to_leader()
        else:
            self.transition_to_follower()

    def transition_to_candidate(self):
        self.state = 'Candidate'
        self.lock.release()
        print(f'Leader Election: Candidate state')

    def transition_to_leader(self):
        self.raft.transition_to_leader()
        print(f'Leader Election: Leader state')

    def transition_to_follower(self):
        self.raft.transition_to_follower()
        print(f'Leader Election: Follower state')

    def run(self):
        while True:
            time.sleep(1)
            if self.state == 'Candidate':
                self.handle_message({})