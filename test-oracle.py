from src.providers.mock import MockOracleProvider

provider = MockOracleProvider()

result = provider.create_instance()

print(result)