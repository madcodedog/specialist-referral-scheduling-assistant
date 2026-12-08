import unittest
from dialogue import Assistant
from backend import Backend
from evaluate import SCENARIOS, run_scenario
from nlu import parse

class ScenarioTests(unittest.TestCase):
    def check(self,key):
        for r in run_scenario(SCENARIOS[key]): self.assertTrue(r['pass'],r)
    def test_01_booking(self): self.check('UC01 Complete booking')
    def test_02_missing(self): self.check('UC02 Missing fields')
    def test_03_alternatives(self): self.check('UC03 Alternatives')
    def test_04_correction(self): self.check('UC04 Correction')
    def test_05_review(self): self.check('UC05 Review before confirmation')
    def test_06_invalid(self): self.check('TC06 Invalid referral')
    def test_07_unsupported(self): self.check('TC07 Unsupported specialty')
    def test_08_isolation(self):
        shared=Backend(); a=Assistant(shared); b=Assistant(shared)
        a.respond('cardiology REF-1001 central'); self.assertEqual(b.state.code,''); self.assertIn('No appointment',b.respond('confirm'))
    def test_09_conflict(self):
        shared=Backend(); a=Assistant(shared); b=Assistant(shared)
        for bot in (a,b): bot.respond('cardiology REF-1001 central')
        self.assertIn('confirmed',a.respond('confirm')); self.assertIn('could not be confirmed',b.respond('confirm'))
    def test_10_mismatch_correction(self):
        a=Assistant(); self.assertIn('do not match',a.respond('neurology REF-1001 central')); self.assertIn('Available:',a.respond('cardiology'))
    def test_11_empty(self): self.assertIn('enter a message',Assistant().respond(''))
    def test_12_alias(self): self.assertEqual(parse('heart specialist')['specialties'],['cardiology'])
    def test_13_reset(self):
        a=Assistant(); a.respond('cardiology REF-1001 central'); a.respond('reset'); self.assertIn('No appointment',a.respond('confirm'))
    def test_14_decline(self):
        a=Assistant(); a.respond('cardiology REF-1001 central'); a.respond('no'); self.assertIn('No appointment',a.respond('confirm'))
    def test_15_unknown_correction(self):
        a=Assistant(); a.respond('cardiology REF-1001 central'); a.respond('change location to Mysuru'); self.assertIn('No appointment',a.respond('confirm'))
