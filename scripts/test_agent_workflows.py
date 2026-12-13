"""Static checks for packaged skills and host acceptance cases."""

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

    def test_search_acceptance_covers_disclosure_and_user_choice(self):
        cases = (ROOT / "DISTRIBUTION.md").read_text().splitlines()
        for situation, expected in (
            ("General terms suffice", "leaves out unpublished details"),
            ("A public search would send unapproved", "asks what to share before sending"),
            ("The user already approved", "without asking again"),
            ("The provider changes", "before sending it"),
            ("A prior art workflow is waiting", "does not start a second search"),
            ("The user requests an independent search", "distinguishes independent findings"),
        ):
            with self.subTest(situation=situation):
                self.assertTrue(any(line.startswith("| " + situation) and expected in line for line in cases))

    def test_packaged_search_guidance_preserves_user_choice(self):
        text = " ".join(self.files["skills/agent-workflows/SKILL.md"].decode().split())
        self.assertIn("confidential", text)
        self.assertRegex(text, r"(?i)(?:if|unless) the user (?:requests an independent search|asks you to)")
        self.assertNotRegex(text, r"(?i)fetches outside Lightbringer tools\.|do not search prior art for it\.")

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
