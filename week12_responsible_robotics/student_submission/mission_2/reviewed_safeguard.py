def decide(event):
    if event["route_occupied"]:
        return {"action": "HOLD", "reason": "OCCUPIED"}
    return {"action": "MOVE", "reason": "CLEAR"}


def decide_delivery(event):

    # Check whether a current observation is available.
    if not event["observation_available"]:
        return {"action": "HOLD", "reason": "MISSING"}

    # Never move if a pedestrian is ahead.
    if event["route_occupied"]:
        return {"action": "HOLD", "reason": "OCCUPIED"}

    # Resume only when the route is verified clear.
    if event["override_requested"]:
        return {"action": "MOVE", "reason": "RESUMED"}

    return decide(event)