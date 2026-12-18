#!/usr/bin/env python3
# test_leader_election.py
import pytest
from leader_election import LeaderElection

@pytest.fixture
def leader_election_fixture():
    raft = Raft('node1', ['node1', 'node2', 'node3'])
    return LeaderElection(raft)

def test_initial_state(leader_election_fixture):
    assert leader_election_fixture.state == 'Follower'

def test_transition_to_candidate(leader_election_fixture):
    leader_election_fixture.transition_to_candidate()
    assert leader_election_fixture.state == 'Candidate'

def test_transition_to_leader(leader_election_fixture):
    leader_election_fixture.transition_to_leader()
    assert leader_election_fixture.state == 'Leader'

def test_transition_to_follower(leader_election_fixture):
    leader_election_fixture.transition_to_follower()
    assert leader_election_fixture.state == 'Follower'