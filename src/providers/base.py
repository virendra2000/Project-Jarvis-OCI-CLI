from abc import ABC, abstractmethod
from enum import Enum


class OracleResult(Enum):
    SUCCESS = "SUCCESS"
    CAPACITY_ERROR = "CAPACITY_ERROR"
    FATAL_ERROR = "FATAL_ERROR"


class OracleProvider(ABC):

    @abstractmethod
    def create_instance(self):
        pass