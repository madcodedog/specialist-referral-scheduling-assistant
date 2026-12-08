"""Synthetic referral and appointment inventory. No live hospital connection."""
import json
from pathlib import Path
from dataclasses import dataclass
from threading import Lock

DATA = Path(__file__).resolve().parent / 'data'
@dataclass(frozen=True)
class Slot:
    id: str
    specialty: str
    location: str
    when: str
    def describe(self):
        return f'{self.location} on {self.when}'

class Backend:
    def __init__(self):
        self.referrals = json.loads((DATA / 'referrals.json').read_text())
        self.slots = [Slot(**x) for x in json.loads((DATA / 'appointments.json').read_text())]
        self.booked = set()
        self.used = set()
        self.lock = Lock()
    def valid(self, code, specialty):
        return self.referrals.get(code) == specialty
    def available(self, specialty):
        with self.lock:
            return [s for s in self.slots if s.specialty == specialty and s.id not in self.booked]
    def reserve(self, code, specialty, location, slot_id):
        with self.lock:
            if not self.valid(code, specialty) or code in self.used:
                return None
            slot = next((s for s in self.slots if (s.id,s.specialty,s.location)==(slot_id,specialty,location)), None)
            if not slot or slot.id in self.booked:
                return None
            self.booked.add(slot.id)
            self.used.add(code)
            return f'DEMO-{slot.id}'
