import { useState, useEffect } from "react";
import "./Upload.css";

export default function Upload() {
  const [step, setStep] = useState("");

  const uploadVideo = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    await fetch("http://localhost:8000/upload-video", {
      method: "POST",
      body: formData,
    });
  };

  useEffect(() => {
    const interval = setInterval(async () => {
      try {
        const res = await fetch("http://localhost:8000/current-step");
        const data = await res.json();
        setStep(data.step);
      } catch (err) {
        console.log("Waiting for backend...");
      }
    }, 500);

    return () => clearInterval(interval);
  }, []);

  return (
    <div className="upload-container">
      <h2>Upload Experiment Video</h2>

      <input type="file" onChange={uploadVideo} className="file-input" />

      <div className="upload-layout">
        <div className="video-section">
          <p>Popup window will show processed video</p>
        </div>

        <div className="guidance-section">
          <h3>Guidance</h3>
          <p>{step}</p>
        </div>
      </div>
    </div>
  );
}