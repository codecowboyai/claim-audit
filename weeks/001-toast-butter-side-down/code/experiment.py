"""Reproduce Matthews (1995) toast threshold equations with Python stdlib.

This deterministic calculation describes the published lamina model. It does
not estimate household outcome probabilities and does not model butter layers
or arbitrary nonuniform mass distributions.
"""

from __future__ import annotations

import json
import math
from pathlib import Path


HEIGHTS_M = (0.50, 0.75, 1.00, 1.50, 3.00)
HALF_LENGTHS_M = (0.04, 0.05, 0.06)
OVERHANGS = (0.015, 0.02)  # Matthews-reported toast and bread values


def critical_overhang(ratio_h_over_a: float) -> float:
    """Equation (9): minimum overhang parameter for enough rotation."""
    if ratio_h_over_a <= 2:
        raise ValueError("h/a must exceed 2 for the paper's free-fall equation")
    alpha = math.pi**2 / (12 * (ratio_h_over_a - 2))
    discriminant = 1 - 12 * alpha**2
    if discriminant < 0:
        raise ValueError("No real threshold for these dimensions")
    # Stable form of (1 - sqrt(1 - 12 alpha^2)) / (6 alpha).
    return 2 * alpha / (1 + math.sqrt(discriminant))


def critical_height(half_length_m: float, overhang: float) -> float:
    """Equation (24): table height corresponding to a measured overhang."""
    if half_length_m <= 0 or overhang <= 0:
        raise ValueError("Dimensions and overhang must be positive")
    return half_length_m * (
        2 + math.pi**2 * (1 + 3 * overhang**2) / (12 * overhang)
    )


def evaluate_case(height_m: float, half_length_m: float, overhang: float) -> dict:
    ratio = height_m / half_length_m
    threshold = critical_overhang(ratio)
    return {
        "table_height_m": height_m,
        "toast_half_length_m": half_length_m,
        "overhang_parameter": overhang,
        "height_to_half_length_ratio": ratio,
        "critical_overhang_parameter": threshold,
        "model_has_enough_rotation_to_avoid_butter_down": overhang >= threshold,
    }


def main() -> None:
    baseline_height = 0.75
    baseline_half_length = 0.05
    toast_overhang = 0.015
    bread_overhang = 0.02
    baseline_ratio = baseline_height / baseline_half_length

    baseline_threshold = critical_overhang(baseline_ratio)
    toast_critical_height = critical_height(baseline_half_length, toast_overhang)
    bread_critical_height = critical_height(baseline_half_length, bread_overhang)

    # Internal reproduction check: the two algebraic forms must agree.
    reconstructed_overhang = critical_overhang(
        toast_critical_height / baseline_half_length
    )
    assert math.isclose(reconstructed_overhang, toast_overhang, rel_tol=1e-12)

    sensitivity = [
        evaluate_case(height, half_length, overhang)
        for height in HEIGHTS_M
        for half_length in HALF_LENGTHS_M
        for overhang in OVERHANGS
    ]

    results = {
        "status": "completed_deterministic_model_reproduction",
        "preregistration": "frozen before this run on 2026-12-21 America/Chicago",
        "source": "Matthews (1995), equations (9) and (24), DOI 10.1088/0143-0807/16/4/005",
        "implementation": "Python standard library only; no random simulation",
        "primary_reproduction": {
            "reference_height_m": baseline_height,
            "reference_half_length_m": baseline_half_length,
            "reference_height_to_half_length_ratio": baseline_ratio,
            "calculated_critical_overhang": baseline_threshold,
            "paper_rounded_critical_overhang": 0.06,
            "measured_toast_overhang": toast_overhang,
            "calculated_critical_height_for_toast_overhang_m": toast_critical_height,
            "paper_rounded_critical_height_m": 3.0,
            "calculated_critical_height_for_bread_overhang_m": bread_critical_height,
            "baseline_model_interpretation": "At 0.75 m, the source-reported toast overhang (0.015) is below the calculated threshold; the paper's idealized model therefore predicts insufficient rotation to avoid a butter-side-down landing.",
        },
        "sensitivity_cases": sensitivity,
        "scope": {
            "real_world_probability_estimated": False,
            "physical_experiment_run": False,
            "butter_effect_modeled": False,
            "mass_distribution": "Homogeneous rectangular lamina, as in the source model; arbitrary distributions are not modeled.",
        },
    }

    output = Path(__file__).with_name("results.json")
    output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    chart = Path(__file__).with_name("charts") / "critical-height.svg"
    chart.parent.mkdir(exist_ok=True)
    bars = []
    for i, (label, value) in enumerate(
        (("Toast η=0.015", toast_critical_height), ("Bread η=0.020", bread_critical_height))
    ):
        y = 74 + i * 74
        width = 250 * value / 3.2
        bars.append(
            f'<text x="18" y="{y + 18}" font-size="13">{label}</text>'
            f'<rect x="150" y="{y}" width="{width:.1f}" height="30" rx="5" fill="#63835d"/>'
            f'<text x="{158 + width:.1f}" y="{y + 20}" font-size="12">{value:.2f} m</text>'
        )
    chart.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="500" height="225" viewBox="0 0 500 225">'
        '<rect width="100%" height="100%" fill="#faf9f5"/><text x="18" y="28" '
        'font-family="sans-serif" font-size="14" font-weight="600">Model threshold height</text>'
        + "".join(f'<g font-family="sans-serif" fill="#17251f">{bar}</g>' for bar in bars)
        + '<text x="18" y="214" font-family="monospace" font-size="10" fill="#70776e">Matthews (1995) Eq. 24 · idealized lamina · not a probability</text></svg>\n',
        encoding="utf-8",
    )
    print(json.dumps(results["primary_reproduction"], indent=2))
    print(f"Wrote {len(sensitivity)} deterministic sensitivity cases and {chart.name}")


if __name__ == "__main__":
    main()
