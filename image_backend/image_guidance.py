# =========================================
# IMAGE MODE - STRICT BUT CORRECT ENDPOINT CHECK
# =========================================

def get_points(box):
    x1, y1, x2, y2 = box

    # Check 4 corners + top midpoint + bottom midpoint
    return [
        (x1, y1),
        (x2, y1),
        (x1, y2),
        (x2, y2),
        ((x1 + x2) / 2, y1),
        ((x1 + x2) / 2, y2),
    ]


def inside(pt, box, margin):
    x, y = pt
    return (
        box[0] - margin <= x <= box[2] + margin and
        box[1] - margin <= y <= box[3] + margin
    )


def power_connected(wires, sections):
    for wire in wires:
        points = get_points(wire)
        for sec in sections:
            for pt in points:
                if inside(pt, sec, 5):   # SAME margin 5
                    return True
    return False


def io_connected(wires, sections):
    for wire in wires:
        points = get_points(wire)
        for sec in sections:
            for pt in points:
                if inside(pt, sec, 60):  # SAME margin 60
                    return True
    return False


def generate_guidance(d):

    ic_present = len(d["ic"]) > 0
    vcc_connected = power_connected(d["wire"], d["pin_vcc"])
    gnd_connected = power_connected(d["wire"], d["pin_gnd"])
    input_connected = io_connected(d["wire"], d["input_section"])
    output_connected = io_connected(d["wire"], d["output_section"])

    if not ic_present:
        return "Step 1: Place NOT gate IC 7404 correctly."

    if not vcc_connected and not gnd_connected:
        return "Step 2: Connect VCC to pin 14 and GND to pin 7."

    if vcc_connected and not gnd_connected:
        return "VCC connected. Now connect GND."

    if gnd_connected and not vcc_connected:
        return "GND connected. Now connect VCC."

    if not input_connected and not output_connected:
        return "Step 3: Connect INPUT to pin 1/3/5 and OUTPUT to 2/4/6."

    if input_connected and not output_connected:
        return "Input connected. Now connect OUTPUT."

    if output_connected and not input_connected:
        return "Output connected. Now connect INPUT."

    if (
        ic_present
        and vcc_connected
        and gnd_connected
        and input_connected
        and output_connected
    ):
        return "All connections complete. Turn ON voltage and verify NOT gate output."

    return ""