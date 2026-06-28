"""
Terraform lock utilities.
"""

from pathlib import Path

from src.core.paths import TERRAFORM_DIR


class TerraformLock:

    LOCK_FILE = TERRAFORM_DIR / ".terraform.tfstate.lock.info"

    @classmethod
    def is_locked(cls):

        return cls.LOCK_FILE.exists()

    @classmethod
    def remove_lock(cls):

        if cls.LOCK_FILE.exists():
            cls.LOCK_FILE.unlink()