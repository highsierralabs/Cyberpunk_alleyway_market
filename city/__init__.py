"""Mercury Lane city department. All dimensions in metres."""
from .forms import material_set
from .street import paving, signals
from .facades import towers, cross_street
from .skyline import power, blades, crown
from .umbra import club
from .traffic import commuters


def build(k):
    block = k.contract('block')
    m = material_set(k)
    paving(k,m,block)
    towers(k,m,block)
    cross_street(k,m,block)
    power(k,m,block)
    blades(k,m,block)
    crown(k,m,block)
    club(k,m,block)
    signals(k,m)
    commuters(k,m,block)
