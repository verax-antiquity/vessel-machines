"""Where things live. This repo holds the machine work (paper 4).
Measurements, scans and the stonevessel package come from stone-vessel-metrology:
  pip install git+https://github.com/verax-antiquity/stone-vessel-metrology
Set SVM_REPO to a checkout of it (needed only by the scripts that re-measure scans or use its modref tables),
and SVM_WORK to where its pipeline put the downloaded scans and radius grids."""
import os
from pathlib import Path
ANALYSIS = str(Path(__file__).resolve().parent)
SVM_REPO = os.environ.get('SVM_REPO', str(Path(ANALYSIS).parent / 'stone-vessel-metrology'))
SVM_ANALYSIS = SVM_REPO + '/analysis'
WORK = os.environ.get('SVM_WORK', SVM_REPO + '/work')
