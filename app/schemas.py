from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field

class SignType(str, Enum):
CHENELLIUM = "chenelium"
STEEL = "steel"
PLEXI = "plexi"
LIGHTBOX = "lightbox"
NEON_FLEX = "neon_flex"
SMD = "smd"
FRAMELESS = "frameless"
OTHER = "other"

class BackgroundMaterial(str, Enum):
COMPOSITE = "composite"
PARAMETRIC_COMPOSITE = "parametric_composite"
THERMOWOOD = "thermowood"
PARAMETRIC_PVC = "parametric_pvc"
PUNCHED_METAL = "punched_metal"
EXPANDED_METAL = "expanded_metal"
MDF = "mdf"
OTHER = "other"

class InstallationEnvironment(str, Enum):
INDOOR = "indoor"
OUTDOOR = "outdoor"
UNKNOWN = "unknown"

class SignDesignRequest(BaseModel):
description: str = Field(min_length=3)
sign_type: SignType = SignType.OTHER
width_cm: Optional[float] = Field(default=None, gt=0)
height_cm: Optional[float] = Field(default=None, gt=0)
environment: InstallationEnvironment = InstallationEnvironment.UNKNOWN
background_material: Optional[BackgroundMaterial] = None
text_content: Optional[str] = None
lighting: Optional[str] = None
installation_notes: Optional[str] = None
has_reference_image: bool = False

class MissingInformation(BaseModel):
field: str
question: str

class EngineeringChecklist(BaseModel):
items: list[str] = []
safety_warnings: list[str] = []

class MaterialEstimate(BaseModel):
front_area_m2: Optional[float] = None
perimeter_m: Optional[float] = None
notes: list[str] = []

class SignDesignResponse(BaseModel):
status: str
summary: str
missing_information: list[MissingInformation] = []
checklist: EngineeringChecklist
estimate: MaterialEstimate
production_ready: bool = False
