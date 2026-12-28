# Timeline for one run. build.py writes <run>/day.json with absolute times; this file only reads it.
import json, os
ENGINE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(ENGINE)
RUN = os.path.abspath(os.environ['RUN'])
C = json.load(open(os.path.join(RUN, 'day.json')))
DUR = C['dur']
N1, N2, N3, N4, N5 = (C['words'][k] for k in ('n1', 'n2', 'n3', 'n4', 'n5'))
MW = C['mantra_words']                      # relative to the start of each round
REPS = [tuple(r) for r in C['reps']]        # absolute (start, end) of each mantra round
RUKIYE = C['rukiye_index']
DOOR_OPEN = (N1[RUKIYE][2] + 0.1, N1[RUKIYE][2] + 1.7)
DOOR_CLOSE = (DUR - 1.7, DUR - 0.05)
BELLS = [0.0, DOOR_OPEN[0]] + [r[0] - 0.35 for r in REPS] + [N3[0][1] - 0.4, DUR - 2.4]
CONCH = 0.05
SEG = dict(hook=(0, N2[0][1] - 0.3), intro=(N2[0][1] - 0.3, REPS[0][0] - 0.6), mantra=(REPS[0][0] - 0.6, REPS[2][1] + 0.4),
           bless=(REPS[2][1] + 0.4, N4[0][1] - 0.3), cta=(N4[0][1] - 0.3, N5[0][1] - 0.3), end=(N5[0][1] - 0.3, DUR))
