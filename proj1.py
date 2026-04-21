import sys
import unittest
import math
from typing import *
from dataclasses import dataclass

sys.setrecursionlimit(10**6)

@dataclass(frozen=True)
class GlobeRect:
    lo_lat: float
    hi_lat: float
    west_long: float
    east_long: float

@dataclass(frozen=True)
class Region:
    rect: GlobeRect
    name: str
    terrain: str

@dataclass(frozen=True)
class RegionCondition:
    region: Region
    year: int
    pop: int
    ghg_rate: float

region_conditions = [
    RegionCondition(
        region=Region(
            rect=GlobeRect(
                lo_lat=35.4,
                hi_lat=35.9,
                west_long=139.5,
                east_long=140.0
            ),
            name="Tokyo",
            terrain="other"
        ),
        year=2024,
        pop=14000000,
        ghg_rate=7.0e7
    ),

    RegionCondition(
        region=Region(
            rect=GlobeRect(
                lo_lat=-1.5,
                hi_lat=-1.1,
                west_long=36.6,
                east_long=37.0
            ),
            name="Nairobi",
            terrain="other"
        ),
        year=2024,
        pop=5000000,
        ghg_rate=1.0e7
    ),

    RegionCondition(
        region=Region(
            rect=GlobeRect(
                lo_lat=28.0,
                hi_lat=34.0,
                west_long=-150.0,
                east_long=-140.0
            ),
            name="North Pacific Subtropical Slice",
            terrain="ocean"
        ),
        year=2024,
        pop=0,
        ghg_rate=0.0
    ),

    RegionCondition(
        region=Region(
            rect=GlobeRect(
                lo_lat=35.1,
                hi_lat=35.5,
                west_long=-120.9,
                east_long=-120.4
            ),
            name="San Luis Obispo / Cal Poly",
            terrain="other"
        ),
        year=2024,
        pop=70000,
        ghg_rate=8.0e5
    )
]
#purpose: Takes a RegionCondition and returns the tons of CO₂-equivalent
# emitted per person in the region per year. Avoid division by zero
# return 0.0 if population is zero.
def emissions_per_capita(rc: RegionCondition) -> float:
    if rc.pop == 0:
        return 0.0
    return rc.ghg_rate/rc.pop

#purpose: Takes a GlobeRect and returns the estimated
# surface area of the region in square kilometers.
def area(gr: GlobeRect) -> float:
    r = 6378.1
    phi1 = math.radians(gr.lo_lat)
    phi2 = math.radians(gr.hi_lat)
    lam1 = math.radians(gr.west_long)
    lam2 = math.radians(gr.east_long)

    diff = lam2 - lam1
    if diff < 0:
        diff += 2 * math.pi

    return (r ** 2) * diff * abs(math.sin(phi2) - math.sin(phi1))

# purpose: Takes a RegionCondition and returns the tons of CO₂-equivalent per square kilometer.
def emissions_per_square_km(rc: RegionCondition) -> float:
    a = area(rc.region.rect)
    if a == 0:
        return 0.0
    return rc.ghg_rate/a

# purpose: Takes a list of RegionCondition values and returns
# the name of the region with the highest population density
def densest(rc_list: list[RegionCondition]) -> str:
    if rc_list == []:
        raise ValueError
    def density(rc: RegionCondition) -> float:
        rect_area = area(rc.region.rect)
        if rect_area == 0:
            return 0.0
        return rc.pop / rect_area

    def densest_rc(rc_list: list[RegionCondition], idx: int = 0) -> RegionCondition:
        if idx == len(rc_list) - 1:
            return rc_list[idx]

        best_rest = densest_rc(rc_list, idx + 1)

        if density(rc_list[idx]) > density(best_rest):
            return rc_list[idx]
        else:
            return best_rest

    return densest_rc(rc_list).region.name

#Takes a RegionCondition and a number of years.
#Returns a new RegionCondition representing the projected state
# of the region after the given number of years.



def project_condition(rc: RegionCondition, years: int) -> RegionCondition:
    if rc.region.terrain == "ocean":
        rate = 0.0001
    elif rc.region.terrain == "mountains":
        rate = 0.0005
    elif rc.region.terrain == "forest":
        rate = -0.00001
    else:
        rate = 0.0003

    new_pop = int(rc.pop * ((1 + rate) ** years))

    if rc.pop == 0:
        new_ghg_rate = 0.0
    else:
        new_ghg_rate = rc.ghg_rate * (new_pop / rc.pop)

    return RegionCondition(
        region=rc.region,
        year=rc.year + years,
        pop=new_pop,
        ghg_rate=new_ghg_rate
    )