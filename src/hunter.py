"""
Main retry engine for Jarvis Cloud Hunter.
"""

import time

from src.core.config import ConfigLoader
from src.core.logger import JarvisLogger
from src.providers.base import OracleResult
from src.providers.provider_factory import ProviderFactory
from src.notifier import TelegramNotifier


class JarvisHunter:
    """
    Main orchestration class.
    """

    def __init__(self):

        # Load configuration
        self.config = ConfigLoader().load()

        # Initialize logger
        self.logger = JarvisLogger().get_logger()

        # Initialize provider
        self.provider = ProviderFactory.create(
            self.config
        )

        # Initialize notifier
        self.notifier = TelegramNotifier(
            self.config
        )

    def run(self):

        retry_interval = self.config["retry_interval"]
        max_retries = self.config["max_retries"]

        attempt = 1

        self.logger.info("=" * 70)
        self.logger.info("Jarvis Cloud Hunter Started")
        self.logger.info("=" * 70)

        # Startup Notification
        self.notifier.send(
            "🚀 Jarvis Cloud Hunter Started\n\n"
            f"Region: {self.config['region']}\n"
            "Status: Hunting for Oracle A1 Capacity..."
        )

        try:

            while True:

                self.logger.info(f"Attempt #{attempt}")
                self.logger.info("Creating Oracle VM...")

                # ProviderResponse object
                response = self.provider.create_instance()

                result = response.result

                # --------------------------------------------------
                # Success
                # --------------------------------------------------

                if result == OracleResult.SUCCESS:

                    if self.config["dry_run"]:

                        self.logger.info(
                            "Terraform plan completed successfully."
                        )

                    else:

                        self.logger.info(
                            "Oracle VM created successfully."
                        )

                        self.notifier.send(
                            "🎉 Oracle VM Created Successfully!\n\n"
                            f"Region: {self.config['region']}\n"
                            "Shape: VM.Standard.A1.Flex\n\n"
                            "Jarvis Cloud Hunter has completed successfully."
                        )

                    break

                # --------------------------------------------------
                # Capacity Error
                # --------------------------------------------------

                elif result == OracleResult.CAPACITY_ERROR:

                    self.logger.warning(
                        f"Capacity unavailable. Retrying in {retry_interval} seconds..."
                    )

                    if max_retries != 0 and attempt >= max_retries:

                        self.logger.error(
                            "Maximum retry limit reached."
                        )

                        self.notifier.send(
                            "❌ Jarvis Cloud Hunter\n\n"
                            "Maximum retry limit reached.\n"
                            "Hunter has stopped."
                        )

                        break

                    attempt += 1

                    time.sleep(retry_interval)

                # --------------------------------------------------
                # Fatal Error
                # --------------------------------------------------

                else:

                    self.logger.error(
                        "Fatal Terraform error encountered."
                    )

                    self.logger.error(response.output)

                    self.notifier.send(
                        "❌ Jarvis Cloud Hunter\n\n"
                        "A fatal Terraform error occurred.\n"
                        "Please check jarvis.log for details."
                    )

                    break

        except KeyboardInterrupt:

            self.logger.info(
                "Jarvis stopped by user."
            )

            self.notifier.send(
                "🛑 Jarvis Cloud Hunter\n\n"
                "Hunter stopped manually by user."
            )

        finally:

            self.logger.info("=" * 70)
            self.logger.info("Jarvis Cloud Hunter Finished")
            self.logger.info("=" * 70)


if __name__ == "__main__":

    hunter = JarvisHunter()
    hunter.run()