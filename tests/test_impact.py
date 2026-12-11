import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from models.impact_prediction import ChangeImpactPredictor

predictor = ChangeImpactPredictor()

test_cases = [

    (
        "User can login using email",
        "User can login using email and OTP"
    ),

    (
        "User can reset password",
        "User can reset password using OTP"
    ),

    (
        "User receives email notifications",
        "User receives SMS notifications"
    ),

    (
        "User can login",
        "User can make online payments"
    ),

    (
        "User can pay using cards",
        "User can pay using cards and UPI"
    )

]

for i, (old_req, new_req) in enumerate(test_cases, start=1):

    print("\n" + "=" * 60)
    print(f"TEST CASE {i}")
    print("=" * 60)

    report = predictor.generate_report(
        old_req,
        new_req
    )

    print("Old Requirement:")
    print(old_req)

    print("\nNew Requirement:")
    print(new_req)

    print("\nImpact Score:")
    print(report["Impact Score"])

    print("\nSeverity:")
    print(report["Severity"])

    print("\nRisk Level:")
    print(report["Risk Level"])

    print("\nAffected Artifacts:")
    print(report["Affected Artifacts"])