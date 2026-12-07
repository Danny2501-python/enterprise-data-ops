"""Bounded retry for explicitly transient errors. No external API access."""
import time
class TransientError(Exception): pass

def retry(fn, attempts=3, base_delay=0.25, sleep=time.sleep):
    if attempts<1 or base_delay<0: raise ValueError('Invalid retry settings')
    for i in range(attempts):
        try: return fn()
        except TransientError:
            if i+1==attempts: raise
            sleep(base_delay*2**i)
