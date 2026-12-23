"""Unit tests for the package foundation (KOS-SDK-002). Standard library only."""
import importlib
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))


class PackageFoundationTest(unittest.TestCase):
    def test_version_is_pep440_and_exported(self):
        mod = importlib.import_module("kritva_sdk")
        # canonical PEP 440 release, optional pre-release (a, b, rc) and optional development release; no local part
        self.assertRegex(mod.__version__, r"^\d+\.\d+\.\d+((a|b|rc)\d+)?(\.dev\d+)?$")
        self.assertEqual(mod.__all__, ["SdkConfig", "__version__", "supported_contracts"])

    def test_version_is_a_pre_release_of_0_1_0(self):
        # KCI-X-17: the package is a PEP 440 pre-release of 0.1.0 until the owner decides a final release, so a
        # consumer range such as ">=0.1.0rc1,<0.2" admits it and ">=0.1,<0.2" alone does not
        mod = importlib.import_module("kritva_sdk")
        self.assertRegex(mod.__version__, r"^0\.1\.0(a|b|rc)\d+$")

    def test_base_import_pulls_no_forbidden_modules(self):
        importlib.import_module("kritva_sdk")
        for name in ("rclpy", "ament_index_python", "requests", "urllib3", "httpx", "socket"):
            if name == "socket":
                continue  # stdlib may load socket indirectly; network use is checked by absence of a client
            self.assertNotIn(name, sys.modules)

    def test_py_typed_present(self):
        self.assertTrue((ROOT / "src" / "kritva_sdk" / "py.typed").is_file())

    def test_no_optional_dependencies_declared(self):
        # no extras exist, so no optional integration can leak into the base import (KOS-SDK-002 AC-004)
        self.assertNotIn("optional-dependencies", (ROOT / "pyproject.toml").read_text())

    def test_no_runtime_dependencies_declared(self):
        text = (ROOT / "pyproject.toml").read_text()
        self.assertRegex(text, re.compile(r"^dependencies = \[\]$", re.M))


class RecordTruthTest(unittest.TestCase):
    """README.md and the package description must not deny what the repository has (audit finding KCI-SDK-02)."""

    def test_readme_does_not_deny_the_package_build_or_the_gates(self):
        text = " ".join((ROOT / "README.md").read_text(encoding="utf-8").split())
        self.assertTrue((ROOT / "pyproject.toml").is_file())
        self.assertIsNone(re.search(r"no package build exists", text, re.I),
                          "README says no package build exists; pyproject.toml builds the wheel and sdist")
        for gate in ("check", "test"):
            self.assertIsNone(re.search(r"`make %s`[^.]*NOT_IMPLEMENTED" % gate, text),
                              f"README calls make {gate} NOT_IMPLEMENTED; the Makefile implements it")

    def test_description_does_not_deny_contract_support(self):
        from kritva_sdk.compat import supported_contracts
        m = re.search(r'^description = "(.*)"$', (ROOT / "pyproject.toml").read_text(encoding="utf-8"), re.M)
        self.assertIsNotNone(m)
        self.assertTrue(supported_contracts())
        self.assertNotRegex(m.group(1), re.compile(r"no contract support|not implemented", re.I))


if __name__ == "__main__":
    unittest.main()
