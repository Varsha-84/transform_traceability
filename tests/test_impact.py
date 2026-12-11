from models.impact_prediction import ChangeImpactPredictor

predictor = ChangeImpactPredictor()

tests = [

    (
        "User can login using email",
        "User can login using email and OTP"
    ),

    (
        "User can login",
        "User can make online payments"
    ),

    (
        "Reset password",
        "Reset password using OTP"
    )
]

for old_req, new_req in tests:

    report = predictor.generate_report(
        old_req,
        new_req
    )

    print("\n==============================")
    print(f"OLD: {old_req}")
    print(f"NEW: {new_req}")
    print(f"SEVERITY: {report['Severity']}")
    print(f"IMPACT: {report['Impact Score']}%")
    print("==============================")