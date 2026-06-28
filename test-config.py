from src.core.config import ConfigLoader

loader = ConfigLoader()

config = loader.load()

print(config)