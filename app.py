"""VogueLens AR — AI Fit, AR Drape Physics & Sustainable Style Engine.

Core Python engine for HackTheFashion Global'26. Zero external dependencies.
"""

from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass
from typing import Dict, List, Tuple


FIT_EASE_CM: Dict[str, float] = {
    "slim": 2.0,
    "regular": 6.0,
    "oversized": 12.0,
}


@dataclass(frozen=True)
class BodyProfile:
    """User anthropometric measurements in centimeters."""

    height_cm: float
    chest_cm: float
    waist_cm: float
    hip_cm: float
    preferred_fit: str = "regular"

    def validate(self) -> None:
        if not (130.0 <= self.height_cm <= 230.0):
            raise ValueError("height_cm must be between 130 and 230")
        if not (65.0 <= self.chest_cm <= 160.0):
            raise ValueError("chest_cm must be between 65 and 160")
        if not (50.0 <= self.waist_cm <= 150.0):
            raise ValueError("waist_cm must be between 50 and 150")
        if not (70.0 <= self.hip_cm <= 170.0):
            raise ValueError("hip_cm must be between 70 and 170")
        if self.preferred_fit not in FIT_EASE_CM:
            raise ValueError(f"preferred_fit must be one of {sorted(FIT_EASE_CM)}")


@dataclass(frozen=True)
class Garment:
    """Garment metadata, fabric physics properties, and size chart."""

    id: str
    name: str
    category: str
    fabric: str
    gsm: int
    stretch_pct: float
    drape_factor: float  # 0.1 (stiff) to 1.0 (fluid)
    sustainability_score: int  # 0 to 100
    water_liters_saved: float
    hex_color: str
    price_usd: float
    size_chart: Dict[str, Dict[str, float]]


@dataclass(frozen=True)
class FitRecommendation:
    """AI fit prediction, tension zones, AR drape parameters, and eco impact."""

    garment_id: str
    garment_name: str
    recommended_size: str
    fit_score: float
    confidence_pct: float
    return_risk_reduction_pct: float
    zone_status: Dict[str, str]
    drape_physics: Dict[str, float]
    eco_impact: Dict[str, float]
    paired_garment_ids: List[str]


DEFAULT_CATALOG: Tuple[Garment, ...] = (
    Garment(
        id="vl-trench-01",
        name="AeroWeave Recycled Trench",
        category="outerwear",
        fabric="Recycled Nylon Gabardine",
        gsm=240,
        stretch_pct=4.0,
        drape_factor=0.45,
        sustainability_score=91,
        water_liters_saved=1850.0,
        hex_color="#c8a97e",
        price_usd=198.0,
        size_chart={
            "XS": {"chest": 92, "waist": 78, "hip": 96},
            "S": {"chest": 98, "waist": 84, "hip": 102},
            "M": {"chest": 104, "waist": 90, "hip": 108},
            "L": {"chest": 112, "waist": 98, "hip": 116},
            "XL": {"chest": 120, "waist": 106, "hip": 124},
        },
    ),
    Garment(
        id="vl-silk-02",
        name="Lumen Bio-Silk Slip Dress",
        category="dress",
        fabric="Fermented Bio-Silk Satin",
        gsm=115,
        stretch_pct=6.0,
        drape_factor=0.92,
        sustainability_score=95,
        water_liters_saved=2400.0,
        hex_color="#8b5cf6",
        price_usd=165.0,
        size_chart={
            "XS": {"chest": 84, "waist": 68, "hip": 92},
            "S": {"chest": 90, "waist": 74, "hip": 98},
            "M": {"chest": 96, "waist": 80, "hip": 104},
            "L": {"chest": 104, "waist": 88, "hip": 112},
            "XL": {"chest": 112, "waist": 96, "hip": 120},
        },
    ),
    Garment(
        id="vl-knit-03",
        name="Kinetic Merino Rib Pullover",
        category="top",
        fabric="ZQ Regenerative Merino",
        gsm=310,
        stretch_pct=22.0,
        drape_factor=0.62,
        sustainability_score=89,
        water_liters_saved=1320.0,
        hex_color="#14b8a6",
        price_usd=128.0,
        size_chart={
            "XS": {"chest": 88, "waist": 74, "hip": 90},
            "S": {"chest": 94, "waist": 80, "hip": 96},
            "M": {"chest": 100, "waist": 86, "hip": 102},
            "L": {"chest": 108, "waist": 94, "hip": 110},
            "XL": {"chest": 116, "waist": 102, "hip": 118},
        },
    ),
    Garment(
        id="vl-denim-04",
        name="Zero-Dye Hemp Wide Trousers",
        category="bottom",
        fabric="Organic Hemp-Cotton Selvedge",
        gsm=380,
        stretch_pct=2.0,
        drape_factor=0.28,
        sustainability_score=96,
        water_liters_saved=3100.0,
        hex_color="#3b82f6",
        price_usd=142.0,
        size_chart={
            "XS": {"chest": 86, "waist": 68, "hip": 94},
            "S": {"chest": 92, "waist": 74, "hip": 100},
            "M": {"chest": 98, "waist": 80, "hip": 106},
            "L": {"chest": 106, "waist": 88, "hip": 114},
            "XL": {"chest": 114, "waist": 96, "hip": 122},
        },
    ),
    Garment(
        id="vl-blazer-05",
        name="Noir Structured Tencel Blazer",
        category="outerwear",
        fabric="Lyocell Tencel Twill",
        gsm=275,
        stretch_pct=8.0,
        drape_factor=0.50,
        sustainability_score=92,
        water_liters_saved=1950.0,
        hex_color="#f43f5e",
        price_usd=215.0,
        size_chart={
            "XS": {"chest": 90, "waist": 76, "hip": 94},
            "S": {"chest": 96, "waist": 82, "hip": 100},
            "M": {"chest": 102, "waist": 88, "hip": 106},
            "L": {"chest": 110, "waist": 96, "hip": 114},
            "XL": {"chest": 118, "waist": 104, "hip": 122},
        },
    ),
)


def hex_to_hue(hex_color: str) -> float:
    """Convert #RRGGBB hex color to HSL hue in degrees [0, 360)."""
    cleaned = hex_color.lstrip("#")
    if len(cleaned) != 6:
        raise ValueError(f"Invalid hex color: {hex_color}")
    r = int(cleaned[0:2], 16) / 255.0
    g = int(cleaned[2:4], 16) / 255.0
    b = int(cleaned[4:6], 16) / 255.0
    mx, mn = max(r, g, b), min(r, g, b)
    delta = mx - mn
    if delta == 0:
        return 0.0
    if mx == r:
        hue = ((g - b) / delta) % 6
    elif mx == g:
        hue = ((b - r) / delta) + 2
    else:
        hue = ((r - g) / delta) + 4
    return (hue * 60.0) % 360.0


def color_harmony_score(hex_a: str, hex_b: str) -> float:
    """Score fashion color harmony in [0, 1] favoring analogous, complementary, and triadic hues."""
    h1 = hex_to_hue(hex_a)
    h2 = hex_to_hue(hex_b)
    diff = abs(h1 - h2)
    diff = min(diff, 360.0 - diff)
    # Peaks near 0 (monochrome/analogous ~30), 120 (triadic), and 180 (complementary)
    targets = (25.0, 120.0, 180.0)
    best_dist = min(abs(diff - t) for t in targets)
    score = math.exp(-((best_dist / 35.0) ** 2))
    return round(max(0.0, min(1.0, score)), 4)


class FashionAIEngine:
    """Anthropometric fit inference, AR cloth drape physics, and outfit recommender."""

    def __init__(self, catalog: Tuple[Garment, ...] = DEFAULT_CATALOG) -> None:
        self.catalog: Dict[str, Garment] = {g.id: g for g in catalog}

    def get_garment(self, garment_id: str) -> Garment:
        if garment_id not in self.catalog:
            raise KeyError(f"Unknown garment_id: {garment_id}")
        return self.catalog[garment_id]

    def compute_drape_physics(self, garment: Garment) -> Dict[str, float]:
        """Derive real-time AR cloth mesh simulation parameters from fabric specs."""
        stiffness = round(max(0.08, min(0.95, 1.0 - garment.drape_factor * 0.78)), 3)
        gravity_sag = round(min(1.5, (garment.gsm / 250.0) * (0.4 + garment.drape_factor)), 3)
        fold_frequency = round(2.0 + garment.drape_factor * 6.5, 2)
        wind_response = round(max(0.1, (1.0 - garment.gsm / 500.0) * garment.drape_factor), 3)
        return {
            "stiffness": stiffness,
            "gravity_sag": gravity_sag,
            "fold_frequency": fold_frequency,
            "wind_response": wind_response,
        }

    def _score_size(
        self, profile: BodyProfile, garment: Garment, dims: Dict[str, float]
    ) -> Tuple[float, Dict[str, str]]:
        target_ease = FIT_EASE_CM[profile.preferred_fit]
        stretch_allowance = (garment.stretch_pct / 100.0) * 18.0

        weights = (
            {"chest": 0.45, "waist": 0.30, "hip": 0.25}
            if garment.category != "bottom"
            else {"chest": 0.10, "waist": 0.45, "hip": 0.45}
        )
        body_map = {
            "chest": profile.chest_cm,
            "waist": profile.waist_cm,
            "hip": profile.hip_cm,
        }

        total_score = 0.0
        zones: Dict[str, str] = {}
        for zone, weight in weights.items():
            actual_ease = dims[zone] - body_map[zone]
            effective_ease = actual_ease + stretch_allowance * 0.5
            error = effective_ease - target_ease
            sigma = 5.5 + stretch_allowance * 0.35
            zone_score = math.exp(-0.5 * (error / sigma) ** 2)
            total_score += weight * zone_score

            if actual_ease < -stretch_allowance:
                zones[zone] = "Tight"
            elif actual_ease < target_ease - 3.5:
                zones[zone] = "Snug"
            elif actual_ease <= target_ease + 4.5:
                zones[zone] = "Optimal"
            else:
                zones[zone] = "Relaxed"

        return total_score, zones

    def recommend(self, profile: BodyProfile, garment_id: str) -> FitRecommendation:
        """Predict optimal garment size, AR physics, eco impact, and paired outfits."""
        profile.validate()
        garment = self.get_garment(garment_id)

        scored: List[Tuple[float, str, Dict[str, str]]] = []
        for size_label, dims in garment.size_chart.items():
            score, zones = self._score_size(profile, garment, dims)
            scored.append((score, size_label, zones))

        scored.sort(key=lambda item: item[0], reverse=True)
        best_score, best_size, best_zones = scored[0]
        second_score = scored[1][0] if len(scored) > 1 else 0.0

        margin = max(0.0, best_score - second_score)
        confidence = min(99.0, max(58.0, (best_score * 82.0) + (margin * 45.0)))
        return_risk_reduction = min(78.0, round(best_score * 68.0 + 6.0, 1))

        # Eco impact: avoiding ~1.2 bracket-bought return shipments per confident fit
        co2_saved_kg = round(3.8 * (return_risk_reduction / 100.0) + (garment.sustainability_score / 40.0), 2)
        water_saved = round(garment.water_liters_saved * (0.5 + 0.5 * best_score), 1)

        # Pair with complementary garments from different categories
        pairings = [
            (color_harmony_score(garment.hex_color, other.hex_color), other.id)
            for other in self.catalog.values()
            if other.id != garment.id and other.category != garment.category
        ]
        pairings.sort(key=lambda item: item[0], reverse=True)
        paired_ids = [gid for _, gid in pairings[:2]]

        return FitRecommendation(
            garment_id=garment.id,
            garment_name=garment.name,
            recommended_size=best_size,
            fit_score=round(best_score * 100.0, 1),
            confidence_pct=round(confidence, 1),
            return_risk_reduction_pct=return_risk_reduction,
            zone_status=best_zones,
            drape_physics=self.compute_drape_physics(garment),
            eco_impact={
                "co2_saved_kg": co2_saved_kg,
                "water_liters_saved": water_saved,
                "sustainability_score": float(garment.sustainability_score),
            },
            paired_garment_ids=paired_ids,
        )


def main() -> None:
    engine = FashionAIEngine()
    sample_profile = BodyProfile(
        height_cm=172.0,
        chest_cm=94.0,
        waist_cm=78.0,
        hip_cm=98.0,
        preferred_fit="regular",
    )
    result = engine.recommend(sample_profile, "vl-silk-02")
    print(json.dumps(asdict(result), indent=2))


if __name__ == "__main__":
    main()
