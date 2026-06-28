from src.core.logger import JarvisLogger

from src.providers.base import OracleProvider

from src.providers.terraform_runner import TerraformRunner

from src.providers.terraform_parser import TerraformParser

from src.providers.terraform_lock import TerraformLock

class TerraformProvider(OracleProvider):

    def __init__(self, dry_run):

        self.dry_run = dry_run

        self.logger = JarvisLogger().get_logger()

    def create_instance(self):

        if self.dry_run:

            command = [
                "terraform",
                "plan",
            ]

        else:

            command = [
                "terraform",
                "apply",
                "-auto-approve",
            ]

        self.logger.info(f"Executing {' '.join(command)}")
        
        if TerraformLock.is_locked():
            self.logger.warning(
            "Terraform state lock detected."
            )

            TerraformLock.remove_lock()

            self.logger.info(
                "Removed stale Terraform lock."
            )

        result = TerraformRunner.execute(command)

        output = result.stdout + result.stderr

        self.logger.info(output)

        return TerraformParser.parse(
            output,
            result.returncode,
            self.dry_run,
        )