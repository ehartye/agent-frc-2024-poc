"""Own-side staging corridor glide when no Note or chute slot is available."""

from math import hypot


def decide(obs, params, memory):
    if obs.phase == "AUTONOMOUS":
        if float(obs.now_s) < 7.0:
            return None
        sgn_x = 1.0 if obs.alliance == "BLUE" else -1.0
        pts = (
            (round(sgn_x * 5.1, 3), -3.486),
            (round(sgn_x * 5.1, 3), -1.743),
        )
        pause_s = 2.0
    elif obs.phase == "DRIVER_OPERATED":
        slot = 0
        if obs.self_id and obs.self_id[-1].isdigit():
            slot = (int(obs.self_id[-1]) - 1) % 3
        sgn_x = -1.0 if obs.alliance == "BLUE" else 1.0
        lane_y = round(3.25 - 0.40 * slot, 3)
        x_far = round(sgn_x * 5.65, 3)
        x_near = round(sgn_x * 2.95, 3)
        pts = ((x_far, lane_y), (x_near, lane_y))
        pause_s = 2.0
    else:
        return None
    n_pts = len(pts)
    px, py = obs.pose_xy
    now_s = float(obs.now_s)
    last_t = float(memory.get("last_t", -9.0))
    stop_xy = memory.get("last_stop_xy") if (now_s - last_t) <= 2.5 else None
    moved_since_stop = 99.0 if stop_xy is None else hypot(px - float(stop_xy[0]), py - float(stop_xy[1]))
    near_lane = min(hypot(pt[0] - px, pt[1] - py) for pt in pts) <= 1.6
    if now_s - last_t > 0.50 or memory.get("phase") != obs.phase or "pause_until" not in memory:
        memory["phase"] = obs.phase
        wait_s = 1.05 if moved_since_stop >= 0.70 else 0.0
        memory["pause_until"] = now_s + wait_s
        if wait_s > 0.0:
            memory["last_stop_xy"] = [px, py]
        best_i = min(range(n_pts), key=lambda i: hypot(pts[i][0] - px, pts[i][1] - py))
        if near_lane:
            best_i = max(range(n_pts), key=lambda i: hypot(pts[i][0] - px, pts[i][1] - py))
        memory["idx"] = best_i
        memory["move_t"] = now_s + wait_s
    memory["last_t"] = now_s
    if now_s < float(memory["pause_until"]):
        return {
            "goal_id": f"source-stage-wait-{obs.alliance.lower()}",
            "action": "stop",
            "outcome": "running",
            "reason": "source_staging_pause",
        }
    idx = int(memory.get("idx", 0)) % n_pts
    tx, ty = pts[idx]
    moving_s = now_s - float(memory.get("move_t", now_s))
    dist_t = hypot(tx - px, ty - py)
    toggle = (moving_s >= 0.8 and dist_t <= 0.55) or (dist_t <= 1.4 and moving_s >= 3.2) or (moving_s >= 6.0)
    if toggle:
        memory["idx"] = (idx + 1) % n_pts
        turn_wait = pause_s
        memory["pause_until"] = now_s + turn_wait
        memory["move_t"] = now_s + turn_wait
        if turn_wait > 0.0:
            memory["last_stop_xy"] = [px, py]
            return {
                "goal_id": f"source-stage-turn-{obs.alliance.lower()}",
                "action": "stop",
                "outcome": "running",
                "reason": "source_staging_turn_pause",
            }
        tx, ty = pts[memory["idx"]]
        idx = memory["idx"]
    return {
        "goal_id": f"source-stage-{obs.alliance.lower()}-{idx}",
        "action": "drive_to_point",
        "outcome": "running",
        "reason": "source_staging_glide",
        "target_xy": [tx, ty],
    }
