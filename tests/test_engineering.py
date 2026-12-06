from app.schemas import SignDesignRequest
from app.engineering import analyze_sign

def test_missing_information():
request = SignDesignRequest(description="تابلو مغازه")
result = analyze_sign(request)

assert result.status == "needs_information"
assert len(result.missing_information) >= 1
assert result.production_ready is False

def test_basic_dimensions():
request = SignDesignRequest(
description="تابلو کامپوزیت",
width_cm=300,
height_cm=100,
environment="outdoor",
background_material="composite"
)

result = analyze_sign(request)

assert result.estimate.front_area_m2 == 3.0
assert result.estimate.perimeter_m == 8.0
assert result.production_ready is False
