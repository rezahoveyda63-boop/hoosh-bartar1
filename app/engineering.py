from app.schemas import (
SignDesignRequest,
SignDesignResponse,
MissingInformation,
EngineeringChecklist,
MaterialEstimate,
)

def analyze_sign(request: SignDesignRequest) -> SignDesignResponse:
missing = []
checklist = []
warnings = []
notes = []

if request.width_cm is None:
    missing.append(MissingInformation(
        field="width_cm",
        question="عرض تابلو چند سانتی‌متر است؟"
    ))

if request.height_cm is None:
    missing.append(MissingInformation(
        field="height_cm",
        question="ارتفاع تابلو چند سانتی‌متر است؟"
    ))

if request.environment.value == "unknown":
    missing.append(MissingInformation(
        field="environment",
        question="تابلو برای فضای داخلی است یا بیرونی؟"
    ))

if request.background_material is None:
    missing.append(MissingInformation(
        field="background_material",
        question="جنس زمینه تابلو چیست؟"
    ))

area = None
perimeter = None

if request.width_cm and request.height_cm:
    width_m = request.width_cm / 100
    height_m = request.height_cm / 100

    area = round(width_m * height_m, 3)
    perimeter = round(2 * (width_m + height_m), 3)

    checklist.append(
        f"ابعاد اولیه تابلو: {request.width_cm} × {request.height_cm} سانتی‌متر"
    )
    checklist.append(f"مساحت نمای تابلو: {area} مترمربع")
    checklist.append(f"محیط تقریبی تابلو: {perimeter} متر")

if request.environment.value == "outdoor":
    warnings.append(
        "برای نصب بیرونی، مقاومت در برابر باران، باد و اتصالات باید بررسی شود."
    )

if request.lighting:
    checklist.append(f"نوع نورپردازی درخواستی: {request.lighting}")

if request.background_material:
    checklist.append(
        f"جنس زمینه انتخابی: {request.background_material.value}"
    )

if not checklist:
    checklist.append("پس از تکمیل اطلاعات سفارش، بررسی فنی انجام می‌شود.")

if missing:
    summary = "اطلاعات سفارش ناقص است؛ ابتدا موارد مشخص‌شده تکمیل شوند."
    status = "needs_information"
else:
    summary = "تحلیل اولیه انجام شد؛ طرح هنوز آماده تولید نیست."
    status = "analyzed"

notes.append(
    "این برآورد مقدماتی است و جایگزین نقشه اجرایی و تأیید متخصص نیست."
)

return SignDesignResponse(
    status=status,
    summary=summary,
    missing_information=missing,
    checklist=EngineeringChecklist(
        items=checklist,
        safety_warnings=warnings
    ),
    estimate=MaterialEstimate(
        front_area_m2=area,
        perimeter_m=perimeter,
        notes=notes
    ),
    production_ready=False
)
