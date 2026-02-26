import { Link } from "react-router-dom";
import "./Navbar.css";

export default function Navbar() {
  return (
    <nav className="navbar">
      <div className="logo">Smart Lab Assistant</div>

      <div className="nav-links">
        <Link to="/">Home</Link>
        <Link to="/manual">Manual</Link>
        <Link to="/experiment">Experiment</Link>
        <Link to="/upload">Upload</Link>
      </div>
    </nav>
  );
}