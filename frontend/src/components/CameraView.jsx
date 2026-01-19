import { useEffect, useRef } from "react";
import "./CameraView.css";

function CameraView({ onFrameCapture }) {
  const videoRef = useRef(null);
  const canvasRef = useRef(null);

  useEffect(() => {
    async function startCamera() {
      const stream = await navigator.mediaDevices.getUserMedia({ video: true });
      videoRef.current.srcObject = stream;
    }
    startCamera();
  }, []);

  // Capture frame every 5 seconds
  useEffect(() => {
    const interval = setInterval(() => {
      const canvas = canvasRef.current;
      const video = videoRef.current;

      if (!canvas || !video) return;

      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;

      const ctx = canvas.getContext("2d");
      ctx.drawImage(video, 0, 0);

      const imageData = canvas.toDataURL("image/jpeg");
      onFrameCapture(imageData);

    }, 5000);

    return () => clearInterval(interval);
  }, [onFrameCapture]);

  return (
    <div className="camera-container">
      <video ref={videoRef} autoPlay playsInline />
      <canvas ref={canvasRef} style={{ display: "none" }} />
    </div>
  );
}

export default CameraView;
