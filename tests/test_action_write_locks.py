import subprocess
import sys
import unittest


class ActionWriteLockTests(unittest.TestCase):
    def test_precreated_and_new_action_locks_are_unnamed(self):
        # Use a fresh interpreter so the default context is set before Ansible creates locks.
        subprocess.run([sys.executable, '-c', """
import multiprocessing
multiprocessing.set_start_method('spawn')

from ansible.cli.adhoc import AdHocCLI
from ansible.executor.action_write_locks import action_write_locks

assert 'copy' in action_write_locks and 'debug' not in action_write_locks
rc = AdHocCLI(['ansible', '-i', 'fixture_host,', 'all', '-m', 'debug', '-a', 'msg=ok']).run()
assert rc == 0 and 'debug' in action_write_locks
for action, lock in action_write_locks.items():
    assert lock._semlock.name is None, action
"""], check=True, timeout=30)
