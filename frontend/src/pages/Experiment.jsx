import { useRef, useState } from "react";
import "./Experiment.css";

export default function Experiment() {
  const videoRef = useRef(null);
  const canvasRef = useRef(null);
  const runningRef = useRef(false);

  const [running, setRunning] = useState(false);
  const [guidance, setGuidance] = useState(
    "Press START to begin experiment"
  );

  const startCamera = async () => {
    await fetch("http://127.0.0.1:9000/reset");

    const stream = await navigator.mediaDevices.getUserMedia({
      video: true,
    });

    videoRef.current.srcObject = stream;

    runningRef.current = true;   // 🔥 important
    setRunning(true);

    sendFrame();  // start loop
  };

  const stopCamera = () => {
    if (videoRef.current?.srcObject) {
      videoRef.current.srcObject.getTracks().forEach(track =>
        track.stop()
      );
    }

    runningRef.current = false;   // 🔥 stop loop
    setRunning(false);
  };

  const sendFrame = async () => {
    if (!runningRef.current) return;

    const canvas = canvasRef.current;
    const ctx = canvas.getContext("2d");

    ctx.drawImage(videoRef.current, 0, 0, 640, 480);

    canvas.toBlob(async (blob) => {
      if (!blob) return;

      const formData = new FormData();
      formData.append("file", blob, "frame.jpg");

      try {
        const res = await fetch(
          "http://127.0.0.1:9000/process-frame",
          {
            method: "POST",
            body: formData,
          }
        );

        const data = await res.json();
        setGuidance(data.guidance);

        ctx.clearRect(0, 0, 640, 480);
        ctx.drawImage(videoRef.current, 0, 0, 640, 480);

        ctx.strokeStyle = "lime";
        ctx.lineWidth = 2;
        ctx.font = "14px Arial";
        ctx.fillStyle = "lime";

        data.boxes.forEach((box) => {
          ctx.strokeRect(
            box.x1,
            box.y1,
            box.x2 - box.x1,
            box.y2 - box.y1
          );

          ctx.fillText(
            `${box.label} (${box.confidence})`,
            box.x1,
            box.y1 - 5
          );
        });

      } catch (err) {
        console.error(err);
      }

      if (runningRef.current) {
        setTimeout(sendFrame, 300);
      }

    }, "image/jpeg");
  };

  return (
    <div className="exp-container">
      <h1 className="exp-title">
        NOT Gate Virtual AI Lab
      </h1>

      <div className="controls">
        <button
          className="start-btn"
          onClick={startCamera}
          disabled={running}
        >
          Start
        </button>

        <button
          className="stop-btn"
          onClick={stopCamera}
          disabled={!running}
        >
          Stop
        </button>
      </div>

      <div className="exp-layout">
        <div className="camera-section">
          <h2>Live Camera</h2>

          <div style={{ position: "relative" }}>
            <video
              ref={videoRef}
              autoPlay
              width="640"
              height="480"
            />
            <canvas
              ref={canvasRef}
              width="640"
              height="480"
              style={{
                position: "absolute",
                top: 0,
                left: 0
              }}
            />
          </div>
        </div>

        <div className="guidance-section">
          <h2>Guidance</h2>
          <div className="guidance-box">
            {guidance}
          </div>
        </div>
      </div>
    </div>
  );
}