#!/usr/bin/env python3
# test_state_machine.py
import pytest
from state_machine import StateMachine

@pytest.fixture
def state_machine_fixture():
    return StateMachine()

def test_process_message(state_machine_fixture):
    state_machine_fixture.process_message({'state': 'NEW_STATE'})
    assert state_machine_fixture.get_current_state() == 'NEW_STATE'

def test_get_state_history(state_machine_fixture):
    state_machine_fixture.process_message({'state': 'STATE1'})
    state_machine_fixture.process_message({'state': 'STATE2'})
    assert state_machine_fixture.get_state_history() == ['STATE1', 'STATE2']