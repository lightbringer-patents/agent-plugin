"""Static naming regressions on packaged skills; not model acceptance tests."""

import re
import unittest

from build_release import package_files
from validate_submission import ROOT


class AgentWorkflowNamingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.files = package_files(ROOT, True)

    def test_skill_uses_the_start_agent_workflow_contract(self):
        text = self.files["skills/agent-workflows/SKILL.md"].decode()
        self.assertIn("name: agent-workflows\n", text)
        self.assertIn("call `start_agent_workflow` with the agent workflow's id (`workflow`)", text)
        self.assertIn("`agent_workflow.outcome` is not null", text)

    def test_skill_keeps_invention_searches_with_the_agent_workflow(self):
        text = " ".join(self.files["skills/agent-workflows/SKILL.md"].decode().split()).lower()
        intro, _, rest = text.partition("## choose an agent workflow")
        wait = rest.partition("## wait")[2].partition("## questions")[0]
        self.assertIn("outside lightbringer tools", intro)
        self.assertRegex(intro, r"do not search\b[^.]*\byourself")
        self.assertRegex(wait, r"do not search\b[^.]*\byourself")

    def test_packaged_skills_do_not_use_the_retired_names(self):
        for name, data in self.files.items():
            if name.startswith("skills/") and name.endswith(".md"):
                text = data.decode()
                self.assertIsNone(re.search(r"journey", text, re.IGNORECASE), name)
                self.assertNotRegex(text, r"\bworkflow skills?\b", name)

    def test_listing_and_host_files_do_not_use_the_retired_names(self):
        for name in ("README.md", "plugin.json", ".antigravity-plugin/plugin.json", ".antigravity-plugin/README.md"):
            text = (ROOT / name).read_text()
            self.assertIsNone(re.search(r"journey", text, re.IGNORECASE), name)
            self.assertNotRegex(text, r"\bworkflow skills?\b", name)


if __name__ == "__main__":
    unittest.main()
