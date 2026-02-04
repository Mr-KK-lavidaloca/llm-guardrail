from enum import Enum


class Decision(str, Enum):
    ALLOW = "allow"
    DEGRADE = "degrade"
    BLOCK = "block"
