from subprocess import run

from src.core.paths import TERRAFORM_DIR


class TerraformRunner:

    @staticmethod
    def execute(command):

        return run(
            command,
            cwd=TERRAFORM_DIR,
            capture_output=True,
            text=True,
        )