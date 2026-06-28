from src.providers.terraform import TerraformProvider


class ProviderFactory:

    @staticmethod
    def create(config):

        if config["mode"] == "terraform":

            return TerraformProvider(
                config["dry_run"]
            )

        raise ValueError("Unsupported provider")