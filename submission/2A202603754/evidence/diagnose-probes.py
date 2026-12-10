"""Record probe exceptions without changing their original result labels."""
import json
import os
import runpy
import sys

events = []
def trace(frame, event, arg):
    if event == 'exception' and frame.f_code.co_filename.endswith('/probes/probes.py'):
        kind, error, _ = arg
        if isinstance(error, OSError):
            events.append({'function': frame.f_code.co_name, 'line': frame.f_lineno,
                           'type': kind.__name__, 'errno': error.errno, 'error': str(error)})
    return trace

sys.path.insert(0, os.path.abspath('probes'))
sys.settrace(trace)
try:
    runpy.run_path('probes/run_probes.py', run_name='__main__')
finally:
    sys.settrace(None)
    print(json.dumps({'exceptions': events}, indent=2), file=sys.stderr)
