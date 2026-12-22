"""Unit tests for the VogueLens AR core AI & drape physics engine."""

import unittest

from app import (
    DEFAULT_CATALOG,
    BodyProfile,
    FashionAIEngine,
    color_harmony_score,
    hex_to_hue,
)


class TestFashionAIEngine(unittest.TestCase):
    def setUp(self) -> None:
        self.engine = FashionAIEngine()

    def test_catalog_loaded(self) -> None:
        self.assertGreaterEqual(len(DEFAULT_CATALOG), 5)
        garment = self.engine.get_garment("vl-silk-02")
        self.assertEqual(garment.category, "dress")

    def test_unknown_garment_raises(self) -> None:
        profile = BodyProfile(170, 92, 76, 98, "regular")
        with self.assertRaises(KeyError):
            self.engine.recommend(profile, "does-not-exist")

    def test_profile_validation(self) -> None:
        bad_height = BodyProfile(100, 90, 75, 95, "regular")
        with self.assertRaises(ValueError):
            bad_height.validate()

        bad_fit = BodyProfile(170, 90, 75, 95, "tailored")
        with self.assertRaises(ValueError):
            bad_fit.validate()

    def test_size_scales_with_measurements(self) -> None:
        petite = BodyProfile(160, 86, 72, 90, "regular")
        tall_broad = BodyProfile(188, 114, 98, 116, "regular")

        rec_small = self.engine.recommend(petite, "vl-trench-01")
        rec_large = self.engine.recommend(tall_broad, "vl-trench-01")

        size_order = ["XS", "S", "M", "L", "XL"]
        self.assertLess(
            size_order.index(rec_small.recommended_size),
            size_order.index(rec_large.recommended_size),
        )
        self.assertGreater(rec_small.fit_score, 60.0)
        self.assertGreater(rec_large.fit_score, 60.0)

    def test_oversized_preference_recommends_larger_or_equal_size(self) -> None:
        slim = BodyProfile(172, 92, 76, 98, "slim")
        oversized = BodyProfile(172, 92, 76, 98, "oversized")

        rec_slim = self.engine.recommend(slim, "vl-blazer-05")
        rec_over = self.engine.recommend(oversized, "vl-blazer-05")

        size_order = ["XS", "S", "M", "L", "XL"]
        self.assertLessEqual(
            size_order.index(rec_slim.recommended_size),
            size_order.index(rec_over.recommended_size),
        )

    def test_drape_physics_differentiates_silk_and_denim(self) -> None:
        silk = self.engine.compute_drape_physics(self.engine.get_garment("vl-silk-02"))
        denim = self.engine.compute_drape_physics(self.engine.get_garment("vl-denim-04"))

        self.assertLess(silk["stiffness"], denim["stiffness"])
        self.assertGreater(silk["fold_frequency"], denim["fold_frequency"])
        self.assertGreater(silk["wind_response"], denim["wind_response"])

    def test_color_harmony_and_outfit_pairings(self) -> None:
        self.assertAlmostEqual(hex_to_hue("#ff0000"), 0.0, places=2)
        self.assertAlmostEqual(hex_to_hue("#00ff00"), 120.0, places=2)
        self.assertGreater(color_harmony_score("#ff0000", "#00ffff"), 0.9)

        profile = BodyProfile(172, 94, 78, 98, "regular")
        rec = self.engine.recommend(profile, "vl-silk-02")
        self.assertEqual(len(rec.paired_garment_ids), 2)
        self.assertNotIn("vl-silk-02", rec.paired_garment_ids)
        self.assertGreater(rec.eco_impact["co2_saved_kg"], 0.0)
        self.assertGreater(rec.eco_impact["water_liters_saved"], 0.0)


if __name__ == "__main__":
    unittest.main()
