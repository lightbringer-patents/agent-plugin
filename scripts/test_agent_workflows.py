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

    def test_search_acceptance_distinguishes_the_service_from_the_publications(self):
        cases = (ROOT / "DISTRIBUTION.md").read_text().splitlines()
        for situation, expected in (
            ("The user asks for a Lightbringer patent search", "`search_public_patents` as a Lightbringer tool"),
            ("General terms suffice", "leaves out unpublished details"),
            ("The scope of an outside search is unclear", "what the outside service would receive"),
            ("The intended terms and outside service are clear", "No extra confirmation"),
            ("A change of service", "Clarifies the new scope"),
            ("A prior art workflow is waiting", "does not start a second search"),
            ("An independent search runs", "distinguishable from the workflow result"),
        ):
            with self.subTest(situation=situation):
                self.assertTrue(any(line.startswith("| " + situation) and expected in line for line in cases))

    def test_packaged_skills_identify_outside_search_services(self):
        # The published skills stay in the package until the next release.
        for skill in ("agent-workflows", "novelty-exploration", "ip-strategy"):
            with self.subTest(skill=skill):
                text = " ".join(self.files[f"skills/{skill}/SKILL.md"].decode().split())
                self.assertIn("Lightbringer cannot control their confidentiality", text)
                self.assertRegex(text, r"outside Lightbringer tools|other web or patent search services")
                self.assertNotRegex(
                    text,
                    r"(?i)follow their choice|proceed without asking again|even when the user agrees"
                    r"|fetches outside Lightbringer tools\.|do not search prior art for it\.",
                )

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
