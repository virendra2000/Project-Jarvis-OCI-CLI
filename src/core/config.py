"""
Configuration Loader for Jarvis Cloud Hunter.

This module is responsible for:
1. Reading config.yaml
2. Validating configuration
3. Returning configuration data
"""

import yaml

from src.core.paths import CONFIG_DIR


class ConfigLoader:
    """
    Loads configuration from config/config.yaml
    """

    def __init__(self) -> None:
        self.config_path = CONFIG_DIR / "config.yaml"

    def load(self) -> dict:
        """
        Load configuration file.

        Returns:
            dict: Configuration dictionary.
        """

        if not self.config_path.exists():
            raise FileNotFoundError(
                f"Configuration file not found: {self.config_path}"
            )

        with open(self.config_path, "r", encoding="utf-8") as file:
            config = yaml.safe_load(file)

        return config