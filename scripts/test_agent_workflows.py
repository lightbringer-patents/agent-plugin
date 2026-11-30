"""Static naming regressions on packaged skills; not model acceptance tests."""

import re
import unittest

from build_release import package_files
from validate_submission import ROOT

SEARCH_RULE = (
    "Do not put invention terms into web or patent searches or fetches outside Lightbringer tools. "
    "While an agent workflow runs for an invention, do not search prior art for it."
)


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
        text = " ".join(self.files["skills/agent-workflows/SKILL.md"].decode().split())
        for heading in ("## Choose an agent workflow", "## Wait", "## Questions"):
            self.assertIn(heading, text)
        intro, _, rest = text.partition("## Choose an agent workflow")
        wait = rest.partition("## Wait")[2].partition("## Questions")[0]
        self.assertIn(SEARCH_RULE, intro)
        self.assertIn("do not search prior art", wait)

    def test_acceptance_case_quotes_the_search_rule(self):
        text = " ".join((ROOT / "DISTRIBUTION.md").read_text().split())
        self.assertIn(SEARCH_RULE, text)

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
