import numpy as np

def rescale(known, listings):
    centre = known.mean(axis=0)
    spread = known.std(axis=0)
    spread[spread == 0] = 1
    return (known - centre) / spread, (listings - centre) / spread