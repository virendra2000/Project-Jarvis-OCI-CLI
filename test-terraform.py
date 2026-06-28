from src.providers.terraform import TerraformProvider

provider = TerraformProvider(
    dry_run=True
)

result = provider.create_instance()

print(result)