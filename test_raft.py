#!/usr/bin/env python3
# test_raft.py
import pytest
from raft import Raft

@pytest.fixture
def raft_fixture():
    nodes = ['node1', 'node2', 'node3']
    return Raft('node1', nodes)

def test_initial_state(raft_fixture):
    assert raft_fixture.state == 'Follower'

def test_transition_to_leader(raft_fixture):
    raft_fixture.transition_to_leader()
    assert raft_fixture.state == 'Leader'

def test_transition_to_follower(raft_fixture):
    raft_fixture.transition_to_follower()
    assert raft_fixture.state == 'Follower'

def test_transition_to_candidate(raft_fixture):
    raft_fixture.transition_to_candidate()
    assert raft_fixture.state == 'Candidate'