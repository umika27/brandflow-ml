import json

DEFAULT_WEIGHTS = {
    "semantic": 0.5,
    "clarity": 0.3,
    "pause": 0.2,
    "hook_bias": 0.2
}

def load_feedback(path="feedback/feedback.jsonl"):
    feedback = []
    try:
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue  # ✅ skip empty lines
                feedback.append(json.loads(line))
    except FileNotFoundError:
        pass
    return feedback


def adjust_weights(feedback, weights=DEFAULT_WEIGHTS.copy()):
    if not feedback:
        return weights

    hook_preferences = [f["preferred_hook"] for f in feedback]

    # If users prefer later hooks → reduce early bias
    avg_hook_time = sum(hook_preferences) / len(hook_preferences)

    if avg_hook_time > 20:
        weights["semantic"] += 0.1
        weights["hook_bias"] -= 0.1
    else:
        weights["hook_bias"] += 0.1

    # Normalize (important!)
    total = sum(weights.values())
    for k in weights:
        weights[k] /= total

    return weights
