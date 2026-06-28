"""
Mock Oracle provider used during development.
"""

from src.providers.base import OracleProvider, OracleResult


class MockOracleProvider(OracleProvider):

    def create_instance(self) -> OracleResult:
        return OracleResult.CAPACITY_ERROR