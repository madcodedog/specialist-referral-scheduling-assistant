"""Slot-filling dialogue manager with explicit booking confirmation."""
from state import State
from backend import Backend
from nlu import parse, SPECIALTIES, LOCATIONS
from validation import validate

class Assistant:
    def __init__(self, backend=None):
        self.backend = backend if backend is not None else Backend()
        self.state = State()
    def respond(self, text):
        error = validate(text)
        if error: return error
        p = parse(text); s = self.state; intent = p['intent']
        if intent == 'reset':
            self.state = State()
            return 'Conversation reset. Existing bookings are not cancelled.'
        if intent == 'help':
            return 'Use a synthetic referral code, specialty and location. Commands: show slots, confirm, status, reset.'
        if intent == 'status':
            return f'Simulated booking: {s.booking}' if s.booking else 'No confirmed booking in this conversation.'
        if s.booking:
            return 'Booking already confirmed. Use status or reset.'
        if intent == 'decline':
            s.offer = ''
            return 'Offer declined. Enter a location or show slots to search again.'
        if any(len(p[k]) > 1 for k in ('codes','specialties','locations')):
            s.offer = ''
            return 'Please specify one referral code, specialty and location at a time.'
        if intent == 'confirm':
            if not s.offer: return 'No appointment is offered yet. Provide referral details or show slots first.'
            booking = self.backend.reserve(s.code,s.specialty,s.location,s.offer)
            s.offer = ''
            if booking:
                s.booking = booking
                return f'Simulated appointment confirmed. Booking reference: {booking}.'
            return 'Booking could not be confirmed. Referral or slot may already be used. Search again.'
        if not any(p[k] for k in ('codes','specialties','locations')) and not p['start'] and not p['malformed'] and intent != 'search':
            s.offer = ''
            return 'I did not understand. Supported specialties: '+', '.join(SPECIALTIES)+'. Locations: '+', '.join(LOCATIONS)+'.'
        if p['codes'] or p['specialties'] or p['locations'] or p['malformed']:
            s.offer = ''
        if p['specialties']: s.specialty = p['specialties'][0]
        if p['locations']: s.location = p['locations'][0]
        if p['malformed']:
            s.code = ''
            return 'Invalid referral code format. Use REF-1001 format.'
        if p['codes']: s.code = p['codes'][0]
        if s.code and s.code not in self.backend.referrals:
            s.code = ''
            return 'Invalid referral code. Please enter a valid synthetic referral.'
        if not s.code: return 'Please enter your synthetic referral code (format REF-1001).'
        if not s.specialty: return 'Which specialty? '+', '.join(SPECIALTIES)+'.'
        if not self.backend.valid(s.code,s.specialty):
            s.offer = ''
            return 'Referral and specialty do not match. Please correct the code or specialty.'
        if not s.location: return 'Referral matches specialty. Which location? '+', '.join(LOCATIONS)+'.'
        slots = self.backend.available(s.specialty)
        local = next((slot for slot in slots if slot.location == s.location),None)
        if local:
            s.offer = local.id
            return f'Available: {local.describe()}. Type confirm to simulate booking.'
        s.offer = ''
        if slots: return 'No slots at '+s.location+'. Alternatives: '+'; '.join(slot.describe() for slot in slots)+'. Enter an alternative location.'
        return 'No available slots for this specialty in the mock schedule.'
