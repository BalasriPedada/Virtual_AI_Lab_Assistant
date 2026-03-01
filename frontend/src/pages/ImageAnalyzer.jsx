import { useRef, useState } from "react";
import "./ImageAnalyzer.css";

export default function ImageAnalyzer() {
  const canvasRef = useRef(null);
  const [guidance, setGuidance] = useState("");

  const handleUpload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    const res = await fetch("http://127.0.0.1:9100/analyze-image", {
      method: "POST",
      body: formData,
    });

    const data = await res.json();
    setGuidance(data.guidance);

    const img = new Image();
    img.src = URL.createObjectURL(file);

    img.onload = () => {
      const canvas = canvasRef.current;
      const ctx = canvas.getContext("2d");

      canvas.width = img.width;
      canvas.height = img.height;

      ctx.drawImage(img, 0, 0);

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
    };
  };

  return (
    <div className="image-container">
      <h1>Image Step Analyzer</h1>

      <input type="file" accept="image/*" onChange={handleUpload} />

      <canvas ref={canvasRef}></canvas>

      <div className="guidance-box">{guidance}</div>
    </div>
  );
}