from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd


class TraceabilityModel:

    def __init__(self):

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.requirements = pd.read_csv(
            "data/requirements.csv"
        )

        self.design_docs = pd.read_csv(
            "data/design_docs.csv"
        )

    def generate_trace_matrix(self):

        results = []

        requirements = self.requirements.iloc[:, 0].tolist()

        designs = self.design_docs.iloc[:, 0].tolist()

        design_embeddings = self.model.encode(
            designs
        )

        for requirement in requirements:

            req_embedding = self.model.encode(
                [requirement]
            )

            similarities = cosine_similarity(
                req_embedding,
                design_embeddings
            )[0]

            best_index = similarities.argmax()

            score = round(
                float(similarities[best_index]),
                4
            )

            if score >= 0.80:
                confidence = "High"
            elif score >= 0.60:
                confidence = "Medium"
            else:
                confidence = "Low"

            results.append({

                "Requirement":
                    requirement,

                "Design Module":
                    designs[best_index],

                "Similarity":
                    score,

                "Confidence":
                    confidence
            })

        return pd.DataFrame(results)

    def save_trace_matrix(self):

        matrix = self.generate_trace_matrix()

        matrix.to_csv(
            "outputs/trace_matrix.csv",
            index=False
        )

        return matrix


if __name__ == "__main__":

    model = TraceabilityModel()

    matrix = model.save_trace_matrix()

    print(matrix)