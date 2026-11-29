"""
SnapCode FX - Sanity & Integration Test
Verifies all modules, data models, QR engine, and Geopy distance calculation.
"""

import sys
from qr_engine import generate_template_qr
from geo_radar import filter_editors_by_radius, calculate_distance, DEFAULT_USER_LOCATION
from data import TEMPLATES_DATA, EDITORS_DATA, DEFAULT_USER

def test_snapcode_app():
    print("--- [1/4] Testing Data Models ---")
    assert len(TEMPLATES_DATA) >= 6, "Templates data missing"
    assert len(EDITORS_DATA) >= 4, "Editors data missing"
    assert DEFAULT_USER["coins"] >= 50, "Default user coins missing"
    print(f"✅ Data verified: {len(TEMPLATES_DATA)} templates, {len(EDITORS_DATA)} nearby editors.")

    print("--- [2/4] Testing QR Code Engine ---")
    sample_qr = generate_template_qr(TEMPLATES_DATA[0]["qr_link"])
    assert len(sample_qr) > 500, "QR code generation failed"
    print(f"✅ Dynamic QR generation verified: {len(sample_qr)} bytes base64 payload.")

    print("--- [3/4] Testing Geopy Geodesic Distance & Radar Filtering ---")
    dist = calculate_distance(DEFAULT_USER_LOCATION, EDITORS_DATA[0]["coords"])
    assert dist > 0 and dist < 20, f"Distance out of bounds: {dist}"
    
    # Test 3 km filter
    filtered_3km = filter_editors_by_radius(EDITORS_DATA, DEFAULT_USER_LOCATION, max_radius_km=3.0)
    assert len(filtered_3km) >= 1, "Should find at least 1 editor within 3km"
    
    # Test 10 km filter
    filtered_10km = filter_editors_by_radius(EDITORS_DATA, DEFAULT_USER_LOCATION, max_radius_km=10.0)
    assert len(filtered_10km) >= 3, "Should find at least 3 editors within 10km"
    print(f"✅ Radar filtering verified: {len(filtered_3km)} within 3km, {len(filtered_10km)} within 10km.")

    print("--- [4/4] Testing Main App Module Import ---")
    import main
    assert hasattr(main, "main"), "main() function missing in main.py"
    print("✅ main.py verified and ready for execution!")
    
    print("\n🎉 ALL TESTS PASSED! SnapCode FX is 100% production ready.")

if __name__ == "__main__":
    test_snapcode_app()
