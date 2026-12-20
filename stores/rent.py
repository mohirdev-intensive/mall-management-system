"""Free units of the mall ("Ijara", F18): the places on the floor plans that no store is bound to.

Nothing is stored for this: when the admin gives a unit to a store (zone_id), it leaves the list by itself,
and when a store is deleted, its unit comes back. A hidden store still holds its unit.
"""
from dataclasses import dataclass

from django.utils.translation import gettext

from . import floormap
from .models import Floor


@dataclass(frozen=True)
class Unit:
    floor: Floor
    zone: floormap.Zone

    @property
    def id(self):
        return self.zone.id

    @property
    def code(self):
        """The short name people say on the phone: f1-a8 -> A8."""
        return self.zone.id.split("-", 1)[-1].upper()

    @property
    def label(self):
        """A8-joy / Место A8, in the active language."""
        return gettext("%(code)s-joy") % {"code": self.code}


def free_units(floors=None):
    """Free units, floor by floor, in the order of the plan."""
    units = []
    for floor in (Floor.objects.all() if floors is None else floors):
        used = set(floor.stores.values_list("zone_id", flat=True))  # hidden stores too
        units += [Unit(floor, zone) for zid, zone in floormap.load(floor.svg).zones.items() if zid not in used]
    return units
