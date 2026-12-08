"""Rule-based intent recognition and entity extraction."""
import re
SPECIALTIES = {'cardiology': ('cardiology','cardiologist','heart specialist'), 'dermatology': ('dermatology','dermatologist','skin specialist'), 'neurology': ('neurology','neurologist','nerve specialist')}
LOCATIONS = {'Bengaluru Central': ('bengaluru central','central'), 'Whitefield': ('whitefield',), 'Jayanagar': ('jayanagar',)}

def matches(text, aliases):
    return [key for key, names in aliases.items() if any(re.search(r'\b'+re.escape(n)+r'\b',text) for n in names)]

def parse(text):
    t = text.lower().strip().rstrip('.!?')
    commands = {'reset':'reset','start over':'reset','confirm':'confirm','yes':'confirm','yes please':'confirm','book it':'confirm','status':'status','show booking':'status','help':'help','hi':'help','hello':'help','no':'decline','cancel offer':'decline','show slots':'search','available slots':'search'}
    codes = list(dict.fromkeys(re.findall(r'\bref-\d+\b',t)))
    return {'intent':commands.get(t,'collect'), 'codes':[c.upper() for c in codes], 'specialties':matches(t,SPECIALTIES), 'locations':matches(t,LOCATIONS), 'malformed':bool(re.search(r'\bref(?:-\w*|\b)',t)) and not codes, 'start':bool(re.search(r'\b(appointment|schedule|book|referral)\b',t))}
