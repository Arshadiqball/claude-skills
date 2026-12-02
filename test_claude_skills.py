import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import claude_skills as m
class T(unittest.TestCase):
    def test_parse(self):
        skill = m.Skill.parse("# Review\nDescription: Review a diff.\n1. Read the diff\n2. Cite a line\n")
        self.assertEqual(skill.name, "Review")
        self.assertEqual(len(skill.steps), 2)
    def test_missing_step(self):
        with self.assertRaises(ValueError):
            m.Skill.parse("# Review\nDescription: Review a diff.\n")
    def test_no_title(self):
        with self.assertRaises(ValueError):
            m.Skill.parse("Description: nope\n1. Step\n")
