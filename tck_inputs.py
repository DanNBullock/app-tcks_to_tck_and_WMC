import os
import sys
from glob import glob


def find_tcks(tcks_dir):
    """Return the .tck bundles of a neuro/tcks input, sorted by name.

    Standard datasets keep the bundles in a tcks/ folder. Older datasets have
    them loose at the top of the dataset, so when tcks/ holds none, look in
    the folder that would contain it.
    """
    found = sorted(glob(os.path.join(tcks_dir, '*.tck')))
    if not found:
        found = sorted(glob(os.path.join(os.path.dirname(os.path.normpath(tcks_dir)), '*.tck')))
    if not found:
        sys.exit('no .tck files found in %s or the folder above it' % tcks_dir)
    return found
