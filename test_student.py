import unittest
from proj1 import *

class TestRegionFunctions(unittest.TestCase):

    def setUp(self):
        self.tokyo = RegionCondition(
            region=Region(
                rect=GlobeRect(35.4, 35.9, 139.5, 140.0),
                name="Tokyo",
                terrain="other"
            ),
            year=2024,
            pop=14000000,
            ghg_rate=70000000.0
        )

        self.ocean = RegionCondition(
            region=Region(
                rect=GlobeRect(28.0, 34.0, -150.0, -140.0),
                name="North Pacific Slice",
                terrain="ocean"
            ),
            year=2024,
            pop=0,
            ghg_rate=0.0
        )

    def test_emissions_per_capita_regular(self):
        actual = emissions_per_capita(self.tokyo)
        expected = 70000000.0 / 14000000
        self.assertAlmostEqual(actual, expected, places=4)

    def test_emissions_per_capita_zero_population(self):
        actual = emissions_per_capita(self.ocean)
        expected = 0.0
        self.assertAlmostEqual(actual, expected, places=4)

    def test_area_regular(self):
        gr = GlobeRect(0.0, 10.0, 20.0, 30.0)
        self.assertAlmostEqual(area(gr), 1232906.7941, places=4)

    def test_emissions_per_square_km(self):
        rc = RegionCondition(
            region=Region(
                rect=GlobeRect(0.0, 10.0, 20.0, 30.0),
                name="Test",
                terrain="other"
            ),
            year=2024,
            pop=1000,
            ghg_rate=1000000.0
        )

        expected = rc.ghg_rate / area(rc.region.rect)
        self.assertAlmostEqual(emissions_per_square_km(rc), expected, places=4)

    def test_densest(self):
            rc_list = [
                RegionCondition(
                    region=Region(
                        rect=GlobeRect(0.0, 10.0, 0.0, 10.0),
                        name="A",
                        terrain="other"
                    ),
                    year=2024,
                    pop=1000,
                    ghg_rate=5000.0
                ),
                RegionCondition(
                    region=Region(
                        rect=GlobeRect(0.0, 5.0, 0.0, 5.0),
                        name="B",
                        terrain="other"
                    ),
                    year=2024,
                    pop=2000,
                    ghg_rate=8000.0
                )
            ]

            self.assertEqual(densest(rc_list), "B")

    def test_project_condition(self):
        rc = RegionCondition(
            region=Region(
                rect=GlobeRect(10.0, 20.0, 30.0, 40.0),
                name="Testland",
                terrain="other"
            ),
            year=2025,
            pop=1000,
            ghg_rate=5000.0
        )

        projected = project_condition(rc, 10)

        self.assertEqual(projected.region, rc.region)
        self.assertEqual(projected.year, 2035)
        self.assertEqual(projected.pop, int(1000 * (1.0003 ** 10)))
        self.assertAlmostEqual(projected.ghg_rate, 5000.0 * (projected.pop / 1000), places=4)
if __name__ == '__main__':
    unittest.main()