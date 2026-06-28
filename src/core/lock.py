from pathlib import Path

from src.core.paths import PROJECT_ROOT


class JarvisLock:

    LOCK_FILE = PROJECT_ROOT / "jarvis.lock"

    @classmethod
    def acquire(cls):

        if cls.LOCK_FILE.exists():
            return False

        cls.LOCK_FILE.touch()

        return True

    @classmethod
    def release(cls):

        if cls.LOCK_FILE.exists():
            cls.LOCK_FILE.unlink()