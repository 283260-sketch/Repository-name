from circles_stats import radius_sum


def test_radius_sum_basic():
    assert radius_sum(2, 3) == 5
print()

from circles_stats import has_intersection


def test_has_intersection_basic():
    circle_1 = {"x": 0, "y": 0, "r": 2}
    circle_2 = {"x": 0, "y": 3, "r": 1}

    result = has_intersection(circle_1, circle_2)

    assert result["intersects"] is True
    assert result["intersections_count"] == 1
print()

import pytest
from circles_stats import has_intersection


@pytest.mark.parametrize(
    ("circle_1", "circle_2", "expected_intersects", "expected_count"),
    [
        ({"x": 0, "y": 0, "r": 2}, {"x": 0, "y": 3, "r": 1}, True, 1),
        ({"x": 0, "y": 0, "r": 2}, {"x": 0, "y": 3, "r": 2}, True, 2),
        ({"x": 2, "y": -1, "r": 1}, {"x": 1.2, "y": 5, "r": 3}, False, 0),
    ],
)
def test_has_intersection(circle_1, circle_2, expected_intersects, expected_count):
    result = has_intersection(circle_1, circle_2)

    assert result["intersects"] is expected_intersects
    assert result["intersections_count"] == expected_count
print()

# Analýza EKG signálu

