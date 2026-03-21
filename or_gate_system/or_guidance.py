class ORGuidance:

    def __init__(self):
        self.step = 1
        self.input1_wire_id = None

    def update(self, detections):

        # STEP 1 → IC
        if self.step == 1:
            if detections["ic"]:
                self.step = 2
                return "✔ IC placed. Now connect GND to pin 7"
            return "Step 1: Place OR gate IC (7432)"

        # STEP 2 → GND
        elif self.step == 2:
            if detections["gnd_wire"]:
                self.step = 3
                return "✔ GND connected. Now connect VCC to pin 14"
            return "Step 2: Connect GND to pin 7"

        # STEP 3 → VCC
        elif self.step == 3:
            if detections["vcc_wire"]:
                self.step = 4
                return "✔ VCC connected. Now connect Input 1 to pin 1"
            return "Step 3: Connect VCC to pin 14"

        # STEP 4 → INPUT 1
        elif self.step == 4:
            if detections["input1_wire"] is not None:
                self.input1_wire_id = detections["input1_wire"]
                self.step = 5
                return "✔ Input 1 connected. Now connect Input 2 to pin 2"
            return "Step 4: Connect Input 1 to pin 1/4/9/12"

        # STEP 5 → INPUT 2
        elif self.step == 5:
            if (detections["input2_wire"] is not None and
                detections["input2_wire"] != self.input1_wire_id):
                self.step = 6
                return "✔ Input 2 connected. Now connect Output to pin 3"
            return "Step 5: Connect Input 2 to Pin 2/5/10/13"

        # STEP 6 → OUTPUT
        elif self.step == 6:
            if detections["output_wire"]:
                self.step = 7
                return "✔ Output connected. Turn ON supply and check output"
            return "Step 6: Connect Output to pin 3/6/8/11"

        return "Final: Turn ON supply and verify OR gate output"