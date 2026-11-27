import unittest
from src.runbooks import get_runbook, list_runbooks


class RunbookTests(unittest.TestCase):
    def test_discovery_and_lookup(self):
        self.assertEqual(list_runbooks(), ['image_pull', 'readiness', 'recovery'])
        self.assertIn('registry', get_runbook('image_pull'))

    def test_untrusted_topic_rejected(self):
        for topic in ['unknown', '../../secrets', 'run shell']:
            with self.assertRaises(ValueError):
                get_runbook(topic)
