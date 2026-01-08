def generate_editing_plan(scored_segments, brand):
    # Pick hook
    hook = max(scored_segments, key=lambda x: x["hook_score"])

    remaining = [s for s in scored_segments if s != hook]
    remaining.sort(key=lambda x: x["score"], reverse=True)

    selected = [hook]
    total_duration = hook["duration"]

    for seg in remaining:
        if total_duration + seg["duration"] > 45:
            continue
        selected.append(seg)
        total_duration += seg["duration"]
        if total_duration >= 20:
            break

    return {
        "hook": hook,
        "keep_segments": selected,
        "brand": brand
    }
