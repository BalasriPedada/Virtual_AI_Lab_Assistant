import { useState } from "react";
import Header from "./components/Header";
import CameraView from "./components/CameraView";
import StatusPanel from "./components/StatusPanel";
import AlertBox from "./components/AlertBox";
import { predictFrame } from "./services/api";
import "./App.css";

function App() {
  const [status, setStatus] = useState("checking");
  const [message, setMessage] = useState("Waiting for frame...");

  async function handleFrameCapture(image) {
    const res = await predictFrame(image);
    setStatus(res.status);
    setMessage(res.message);
  }

  return (
    <div className="app-container">
      <Header />
      <CameraView onFrameCapture={handleFrameCapture} />
      <StatusPanel status={status} />
      <AlertBox status={status} message={message} />
    </div>
  );
}

export default App;
