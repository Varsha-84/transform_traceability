class ExplainabilityEngine:

    def explain_traceability(
            self,
            requirement,
            design_document,
            similarity
    ):

        if similarity >= 0.85:

            confidence = "High"

        elif similarity >= 0.65:

            confidence = "Medium"

        else:

            confidence = "Low"

        explanation = f"""

Requirement:
{requirement}

Linked Design:
{design_document}

Similarity Score:
{similarity}

Confidence:
{confidence}

Reason:
The transformer model found
strong semantic similarity
between the requirement
and design artifact.

"""

        return explanation