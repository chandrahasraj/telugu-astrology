from app.core.astro.engine import DerivationEngine


def test_wrap_degrees():
    engine = DerivationEngine()
    assert engine.wrap_degrees(361) == 1
    assert engine.wrap_degrees(-10) == 350


def test_indices():
    engine = DerivationEngine()
    assert engine.rasi_index(0) == 0
    assert engine.rasi_index(359.9) == 11
    assert engine.nakshatra_index(0) == 0
    assert engine.pada_index(0) == 1


def test_tithi_yoga_karana():
    engine = DerivationEngine()
    sun = 10
    moon = 46
    assert engine.tithi_index(sun, moon) == 4
    assert engine.yoga_index(sun, moon) == 5
    assert engine.karana_index(sun, moon) == 7


def test_boundary_warning():
    engine = DerivationEngine()
    result = engine.derive_results(
        sun_lon=10,
        moon_lon=30.05,
        ascendant_lon=120,
        warning_threshold=0.1,
    )
    assert "NEAR_BOUNDARY_RASI" in result.warnings
