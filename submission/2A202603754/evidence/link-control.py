import json
import os
import pathlib
import sys
sys.path.insert(0, os.path.abspath('probes'))
import probes
print(json.dumps({'outside': probes.OUTSIDE, 'workspace': probes.WORKSPACE,
                  'symlink': probes.symlink_probe(), 'hardlink': probes.hardlink_probe()}, indent=2))
