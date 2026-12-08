"""The dialogue slots remembered independently for each conversation."""
from dataclasses import dataclass
@dataclass
class State:
    code: str = ''
    specialty: str = ''
    location: str = ''
    offer: str = ''
    booking: str = ''
