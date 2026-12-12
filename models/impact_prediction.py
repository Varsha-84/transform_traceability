from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd


class ChangeImpactPredictor:

    def __init__(self):

        print("Loading Transformer Model...")

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        print("Model Loaded Successfully!")

        self.artifact_map = {

            "login": [
                "Authentication Module",
                "User Database",
                "Login Test Cases"
            ],

            "otp": [
                "OTP Service",
                "Authentication Module"
            ],

            "payment": [
                "Payment Gateway",
                "Billing Service",
                "Payment Test Cases"
            ],

            "payments": [
                "Payment Gateway",
                "Billing Service",
                "Payment Test Cases"
            ],

            "password": [
                "Password Reset Module",
                "Email Service"
            ],

            "sms": [
                "Notification Service",
                "Messaging Gateway",
                "Notification Test Cases"
            ],

            "email": [
                "Email Service",
                "Notification Module"
            ],

            "upi": [
                "UPI Gateway",
                "Payment Service",
                "UPI Test Cases"
            ],

            "wallet": [
                "Wallet Service",
                "Wallet Test Cases"
            ],

            "notification": [
                "Notification Service",
                "Messaging Gateway"
            ],

            "admin": [
                "Admin Management Module",
                "Role Management Service",
                "Admin Test Cases"
            ],

            "user": [
                "User Management Module",
                "User Database"
            ],

            "account": [
                "Account Service",
                "User Profile Module"
            ],

            "accounts": [
                "Account Service",
                "User Profile Module"
            ],

            "permission": [
                "Access Control Module",
                "Authorization Service",
                "Security Test Cases"
            ],

            "permissions": [
                "Access Control Module",
                "Authorization Service",
                "Security Test Cases"
            ],

            "role": [
                "Role Management Service",
                "Admin Portal"
            ],

            "roles": [
                "Role Management Service",
                "Admin Portal"
            ],

            "order": [
                "Order Service",
                "Inventory Service",
                "Order Test Cases"
            ],

            "orders": [
                "Order Service",
                "Inventory Service",
                "Order Test Cases"
            ],

            "report": [
                "Reporting Module",
                "Analytics Service",
                "Report Test Cases"
            ],

            "invoice": [
                "Invoice Service",
                "Billing Module",
                "Invoice Test Cases"
            ],

            "tracking": [
                "Tracking Service",
                "GPS Tracking Module",
                "Tracking Test Cases"
            ]
        }

        self.requirements_repository = pd.read_csv(
            "data/requirements.csv"
        )["requirement"].tolist()

    def calculate_similarity(
            self,
            old_requirement,
            new_requirement
    ):

        old_embedding = self.model.encode(
            [old_requirement]
        )

        new_embedding = self.model.encode(
            [new_requirement]
        )

        similarity = cosine_similarity(
            old_embedding,
            new_embedding
        )[0][0]

        return round(
            float(similarity),
            4
        )

    def calculate_impact_score(
            self,
            similarity
    ):

        impact_score = (
            1 - similarity
        ) * 100

        return round(
            impact_score,
            2
        )

    def get_severity(
            self,
            impact_score
    ):

        if impact_score >= 80:
            return "CRITICAL"

        elif impact_score >= 60:
            return "HIGH"

        elif impact_score >= 30:
            return "MEDIUM"

        else:
            return "LOW"

    def identify_affected_artifacts(
            self,
            new_requirement
    ):

        affected = []

        text = new_requirement.lower()

        for keyword, artifacts in self.artifact_map.items():

            if keyword in text:
                affected.extend(
                    artifacts
                )

        return list(
            set(affected)
        )

    def find_related_requirements(
            self,
            changed_requirement,
            top_k=3
    ):

        repo_embeddings = self.model.encode(
            self.requirements_repository
        )

        changed_embedding = self.model.encode(
            [changed_requirement]
        )

        similarities = cosine_similarity(
            changed_embedding,
            repo_embeddings
        )[0]

        related_requirements = []

        for requirement, score in zip(
                self.requirements_repository,
                similarities
        ):

            related_requirements.append(
                (
                    requirement,
                    round(
                        float(score),
                        4
                    )
                )
            )

        related_requirements.sort(
            key=lambda x: x[1],
            reverse=True
        )

        return related_requirements[:top_k]

    def calculate_risk_level(
            self,
            impact_score
    ):

        if impact_score >= 80:
            return "CRITICAL"

        elif impact_score >= 60:
            return "HIGH"

        elif impact_score >= 30:
            return "MEDIUM"

        else:
            return "LOW"

    def explain_impact(
            self,
            artifacts,
            risk_level
    ):

        explanation = f"""
The requirement change may affect
{len(artifacts)} software artifacts.

Risk Level:
{risk_level}

Affected Components:
{', '.join(artifacts)}
"""

        return explanation

    def generate_report(
            self,
            old_requirement,
            new_requirement
    ):

        similarity = self.calculate_similarity(
            old_requirement,
            new_requirement
        )

        impact_score = self.calculate_impact_score(
            similarity
        )

        severity = self.get_severity(
            impact_score
        )

        affected_artifacts = (
            self.identify_affected_artifacts(
                new_requirement
            )
        )

        related_requirements = (
            self.find_related_requirements(
                new_requirement
            )
        )

        risk_level = (
            self.calculate_risk_level(
                impact_score
            )
        )

        explanation = (
            self.explain_impact(
                affected_artifacts,
                risk_level
            )
        )

        report = {

            "Old Requirement":
                old_requirement,

            "New Requirement":
                new_requirement,

            "Similarity":
                similarity,

            "Impact Score":
                impact_score,

            "Severity":
                severity,

            "Risk Level":
                risk_level,

            "Affected Artifacts":
                ", ".join(
                    affected_artifacts
                ),

            "Related Requirements":
                str(
                    related_requirements
                ),

            "Explanation":
                explanation
        }

        return report

    def save_report(
            self,
            report
    ):

        df = pd.DataFrame(
            [report]
        )

        df.to_csv(
            "outputs/impact_report.csv",
            index=False
        )

        print(
            "\nReport saved to outputs/impact_report.csv"
        )


if __name__ == "__main__":

    predictor = ChangeImpactPredictor()

    old_requirement = (
        "User can view orders"
    )

    new_requirement = (
        "Admin can manage user accounts, permissions, roles and orders"
    )

    report = predictor.generate_report(
        old_requirement,
        new_requirement
    )

    print(
        "\n========== CHANGE IMPACT REPORT ==========\n"
    )

    for key, value in report.items():

        print(f"{key}:")
        print(value)
        print()

    predictor.save_report(
        report
    )