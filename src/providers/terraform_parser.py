"""
Parses Terraform output.
"""

from src.providers.base import OracleResult
from src.providers.response import ProviderResponse


class TerraformParser:

    @staticmethod
    def parse(output: str, exit_code: int, dry_run: bool):

        output_lower = output.lower()

        # --------------------------------------------------
        # Success
        # --------------------------------------------------

        if exit_code == 0:

            return ProviderResponse(
                OracleResult.SUCCESS,
                output,
                exit_code,
            )

        # --------------------------------------------------
        # Retryable Capacity Errors
        # --------------------------------------------------

        retryable_errors = [

            "out of host capacity",

            "out of capacity",

            "outofhostcapacity",

            "host capacity",

            "capacity",

            "no capacity",

            "insufficient capacity",
        ]

        for error in retryable_errors:

            if error in output_lower:

                return ProviderResponse(
                    OracleResult.CAPACITY_ERROR,
                    output,
                    exit_code,
                )

        # --------------------------------------------------
        # Fatal Errors
        # --------------------------------------------------

        return ProviderResponse(
            OracleResult.FATAL_ERROR,
            output,
            exit_code,
        )