# =========================================
# NOT GATE GUIDANCE ENGINE (FINAL STABLE)
# =========================================

state = {
    "ic_done": False,
    "vcc_done": False,
    "gnd_done": False,
    "input_done": False,
    "output_done": False
}

confirm_counter = {
    "vcc": 0,
    "gnd": 0,
    "input": 0,
    "output": 0
}

CONFIRM_POWER = 8
CONFIRM_IO = 6


# ---------- ENDPOINT METHOD ----------
def endpoints(box):
    top = ((box[0] + box[2]) / 2, box[1])
    bottom = ((box[0] + box[2]) / 2, box[3])
    return top, bottom


def inside(pt, box, margin):
    x, y = pt
    return (
        box[0] - margin <= x <= box[2] + margin and
        box[1] - margin <= y <= box[3] + margin
    )


# ---------- POWER CONNECTION (STRICT) ----------
def power_connected(wires, sections):
    for wire in wires:
        top, bottom = endpoints(wire)
        for sec in sections:
            if inside(top, sec, 5) or inside(bottom, sec, 5):
                return True
    return False


# ---------- INPUT OUTPUT CONNECTION ----------
def io_connected(wires, sections):
    for wire in wires:
        top, bottom = endpoints(wire)
        for sec in sections:
            if inside(top, sec, 60) or inside(bottom, sec, 60):
                return True
    return False


def generate_guidance(d):

    # ================= IC =================
    if not state["ic_done"]:
        if len(d["ic"]) > 0:
            state["ic_done"] = True

    if not state["ic_done"]:
        return "Step 1: Place NOT gate IC 7404 correctly."

    # ================= GND =================
    if not state["gnd_done"]:
        if power_connected(d["wire"], d["pin_gnd"]):
            confirm_counter["gnd"] += 1
            if confirm_counter["gnd"] >= CONFIRM_POWER:
                state["gnd_done"] = True
        else:
            confirm_counter["gnd"] = 0

    # ================= VCC =================
    if not state["vcc_done"]:
        if power_connected(d["wire"], d["pin_vcc"]):
            confirm_counter["vcc"] += 1
            if confirm_counter["vcc"] >= CONFIRM_POWER:
                state["vcc_done"] = True
        else:
            confirm_counter["vcc"] = 0

    if not state["vcc_done"] and not state["gnd_done"]:
        return "Step 2: Connect VCC to pin 14 and GND to pin 7."

    if state["vcc_done"] and not state["gnd_done"]:
        return "VCC connected. Now connect GND."

    if state["gnd_done"] and not state["vcc_done"]:
        return "GND connected. Now connect VCC."

    # ================= INPUT =================
    if not state["input_done"]:
        if io_connected(d["wire"], d["input_section"]):
            confirm_counter["input"] += 1
            if confirm_counter["input"] >= CONFIRM_IO:
                state["input_done"] = True
        else:
            confirm_counter["input"] = 0

    # ================= OUTPUT =================
    if not state["output_done"]:
        if io_connected(d["wire"], d["output_section"]):
            confirm_counter["output"] += 1
            if confirm_counter["output"] >= CONFIRM_IO:
                state["output_done"] = True
        else:
            confirm_counter["output"] = 0

    if not state["input_done"] and not state["output_done"]:
        return "Step 3: Connect INPUT to pin 1/3/5 and OUTPUT to 2/4/6."

    if state["input_done"] and not state["output_done"]:
        return "Input connected. Now connect OUTPUT."

    if state["output_done"] and not state["input_done"]:
        return "Output connected. Now connect INPUT."

    # ================= FINAL =================
    if (
        state["ic_done"]
        and state["vcc_done"]
        and state["gnd_done"]
        and state["input_done"]
        and state["output_done"]
    ):
        return "All connections complete. Turn ON voltage and verify NOT gate output."

    return ""