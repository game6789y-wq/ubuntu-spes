"""Guard the Spes build workflow against accidental base/patch substitution."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "kernel-build.yml"
PINNED_KERNEL_COMMIT = "b8463e4b9111517f89da970d1e1145b851ce8d48"


class SourceBasePolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workflow = WORKFLOW.read_text(encoding="utf-8")

    def test_workflow_uses_the_existing_pinned_kernel_base(self):
        self.assertIn(f"KERNEL_COMMIT: {PINNED_KERNEL_COMMIT}", self.workflow)
        self.assertIn(PINNED_KERNEL_COMMIT, self.workflow)

    def test_workflow_does_not_apply_external_device_patch_series(self):
        forbidden = (
            "TAPAS_REF_COMMIT",
            "TAPAS_DTS_BLOB",
            "0001-simpledrm-refresh",
            "Sype0/pmos-tapas",
        )
        for marker in forbidden:
            with self.subTest(marker=marker):
                self.assertNotIn(marker, self.workflow)

        self.assertNotRegex(self.workflow, r"(?m)^\s*git\s+(apply|am)\b")
        self.assertNotRegex(self.workflow, r"(?m)^\s*patch\s+-p")

    def test_dts_compile_uses_this_repositories_spes_candidate(self):
        self.assertIn(
            'cp "$GITHUB_WORKSPACE/dts/sm6225-xiaomi-spes.dts"',
            self.workflow,
        )
        self.assertIn("qcom/sm6225-xiaomi-spes.dtb", self.workflow)


if __name__ == "__main__":
    unittest.main()
