from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

def score_segments(segments, weights):
    """
    segments: list of analyzed segments
    weights: dict with semantic, clarity, pause, hook_bias
    """

    texts = [s["text"] for s in segments]
    embeddings = model.encode(texts)

    scored = []
    for i, s in enumerate(segments):
        semantic_strength = np.linalg.norm(embeddings[i])
        clarity = max(0, s["avg_logprob"] + 1)
        pause_bonus = min(s["pause_before"], 1.0)

        # Base importance score
        base_score = (
            semantic_strength * weights["semantic"] +
            clarity * weights["clarity"] +
            pause_bonus * weights["pause"]
        )

        # 🔥 Hook bias (early segments preferred)
        hook_bias = max(0, 1 - (s["start"] / 30))

        hook_score = base_score + (weights["hook_bias"] * hook_bias)

        scored.append({
            **s,
            "score": round(float(base_score), 3),
            "hook_score": round(float(hook_score), 3)
        })

    return scored
