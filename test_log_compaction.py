#!/usr/bin/env python3
# test_log_compaction.py
import pytest
from log_compaction import LogCompaction

@pytest.fixture
def log_compaction_fixture():
    raft = Raft('node1', ['node1', 'node2', 'node3'])
    return LogCompaction(raft)

def test_initial_state(log_compaction_fixture):
    assert log_compaction_fixture.state == 'Disabled'

def test_transition_to_leader(log_compaction_fixture):
    log_compaction_fixture.transition_to_leader()
    assert log_compaction_fixture.state == 'Enabled'

def test_transition_to_follower(log_compaction_fixture):
    log_compaction_fixture.transition_to_follower()
    assert log_compaction_fixture.state == 'Disabled'