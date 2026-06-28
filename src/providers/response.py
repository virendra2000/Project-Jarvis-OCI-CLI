from dataclasses import dataclass

from src.providers.base import OracleResult


@dataclass
class ProviderResponse:

    result: OracleResult

    output: str

    exit_code: int