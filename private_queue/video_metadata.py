"""Requested video metadata for new posts; never alter existing attempts."""
import json
from pathlib import Path

_CONFIG=json.loads((Path(__file__).resolve().parent/'user_video_metadata.json').read_text(encoding='utf-8'))
TITLE_TAGS=' '.join(_CONFIG['title_hashtags_original'].split())
REQUESTED_DESCRIPTION=_CONFIG['description']
PRESERVED_TAGS='#fivem #Mtfivem'


def _utf16_len(s):
    return len(s.encode('utf-16-le'))//2


def _truncate_utf16(s, limit):
    out=[]; units=0
    for c in s:
        n=_utf16_len(c)
        if units+n>limit: break
        out.append(c);units+=n
    return ''.join(out).rstrip()


def title_with_tags(subject):
    # YouTube title must be one line and <=100 UTF-16 units. Preserve every tag
    # and the start of the real source title, without attributing absent people.
    subject=' '.join(str(subject).split()) or 'أحداث MT'
    budget=100-_utf16_len(TITLE_TAGS)-1
    if budget<=0: raise ValueError('requested title tags exceed YouTube limit')
    return _truncate_utf16(subject,budget)+' '+TITLE_TAGS


def description_with_request(intro, sources):
    # Reserve the complete verbatim text and existing required hashtags; limit
    # source list to whole links and never clip the requested text.
    suffix=REQUESTED_DESCRIPTION+'\n\n'+PRESERVED_TAGS
    budget=4900-len(suffix)-2
    if budget<0: raise ValueError('requested description exceeds limit')
    sources=[str(source) for source in sources]
    first=sources[0] if sources else ''
    # Keep at least the first source even for an unusually long source caption.
    intro_budget=budget-len(first)-(1 if first and intro else 0)
    if intro_budget < 0: raise ValueError('source attribution exceeds limit')
    parts=[str(intro)[:intro_budget].rstrip()] if intro else []
    parts=[p for p in parts if p]
    for source in sources:
        if len('\n'.join(parts+[source]))>budget: break
        parts.append(source)
    prefix='\n'.join(parts)
    return (prefix+'\n\n' if prefix else '')+suffix
