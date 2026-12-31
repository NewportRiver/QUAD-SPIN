import unittest
from software.model import route,midi_relative
class TestModel(unittest.TestCase):
    def test_reposition(self):
        self.assertEqual(route([1,2,3,4],100),(1,2,3,4))
    def test_group(self):
        self.assertEqual(route([1,2,3,4],5,[0,2],True),(6,2,8,4))
    def test_midi(self):
        self.assertEqual(midi_relative(-65),[65,126])
        self.assertEqual(midi_relative(65),[63,2])
