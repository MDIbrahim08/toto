"""
tests/run_tests.py
==================
Standalone test runner using Python built-in unittest so no external packages are needed.
"""

import os
import sys

# Ensure backend root is on sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest

# Import the test functions
from tests.test_trustos_camel import (
    test_ifc_lattice_denning_flow,
    test_privacy_shield_redaction_and_certificate,
    test_crypto_enclave_integrity_verification,
    test_sandbox_ast_validation,
    test_quarantined_agent_neutralizes_injection,
    test_policy_engine_blocks_tainted_sink,
    test_end_to_end_orchestrator_attack_scenario
)


class TestTrustOSSuite(unittest.TestCase):
    def test_01_ifc_lattice(self):
        test_ifc_lattice_denning_flow()

    def test_02_privacy_shield(self):
        test_privacy_shield_redaction_and_certificate()

    def test_03_crypto_enclave(self):
        test_crypto_enclave_integrity_verification()

    def test_04_sandbox_ast(self):
        test_sandbox_ast_validation()

    def test_05_quarantined_agent(self):
        test_quarantined_agent_neutralizes_injection()

    def test_06_policy_engine(self):
        test_policy_engine_blocks_tainted_sink()

    def test_07_orchestrator_attack_scenario(self):
        test_end_to_end_orchestrator_attack_scenario()


if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestTrustOSSuite)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
