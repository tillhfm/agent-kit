import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class VisualReviewGateTest(unittest.TestCase):
    def read(self, path):
        with open(os.path.join(ROOT, path), encoding="utf-8") as f:
            return f.read()

    def test_change_review_requires_visual_proof_and_state_matrix(self):
        text = self.read("plugin/skills/change-review/SKILL.md")
        self.assertIn("## Visual and runtime proof", text)
        self.assertIn("Visual proof:", text)
        self.assertIn(":focus-visible", text)
        self.assertIn("hasTouch: true", text)
        self.assertIn("file a blocking finding under **Correctness**", text)

    def test_ship_passes_visual_evidence_and_cleans_up_after_report(self):
        text = self.read("plugin/skills/ship/SKILL.md")
        self.assertIn("visual evidence line", text)
        self.assertIn("After `finish` completes", text)
        self.assertIn("git -C <main checkout> worktree remove", text)
        self.assertIn("skip this step under `atelier`", text)
        self.assertIn("JUnit XML", text)

    def test_rules_pin_orchestrator_rotation_and_visual_model_floor(self):
        text = self.read("plugin/rules.md")
        self.assertIn("2 build iterations, 15 turns", text)
        self.assertIn("Never use a light model to split logic code", text)
        self.assertIn("`~/.agent-kit/models.md`", text)


if __name__ == "__main__":
    unittest.main()
