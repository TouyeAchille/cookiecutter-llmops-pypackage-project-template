from enum import Enum, StrEnum


class Environment(StrEnum):
    """x"""
    LOCAL = "local"
    DEV = "dev"
    PREPROD = "preprod"
    PROD = "prod"