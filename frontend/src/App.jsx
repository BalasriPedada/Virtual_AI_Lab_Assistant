import { BrowserRouter, Routes, Route } from "react-router-dom";
import Navbar from "./components/Navbar";

import Home from "./pages/Home";
import Upload from "./pages/Upload";
import Manual from "./pages/Manual";
import Experiment from "./pages/Experiment";
import ImageAnalyzer from "./pages/ImageAnalyzer";

export default function App() {
  return (
    <BrowserRouter>
      <Navbar />

      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/upload" element={<Upload />} />
        <Route path="/manual" element={<Manual />} />
        <Route path="/experiment" element={<Experiment />} />
        <Route path="/image-analyzer" element={<ImageAnalyzer />} />
      </Routes>
    </BrowserRouter>
  );
}