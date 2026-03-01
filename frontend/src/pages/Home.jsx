import { Link } from "react-router-dom";
import "./Home.css";

function Home() {
  return (
    <div className="home">

      {/* HERO */}
      <section className="hero">
        <div className="hero-inner">
          <h1>Virtual AI Lab Assistant</h1>
          <p>
            AI-powered real-time guidance system for digital electronics
            experiments. Learn, build, and verify circuits with confidence.
          </p>

          <div className="hero-buttons">
            <Link to="/experiment">
              <button className="primary">Start Experiment</button>
            </Link>

            <Link to="/manual">
              <button className="secondary">Read Manual</button>
            </Link>

            <Link to="/upload">
              <button className="upload-btn">Upload Video</button>
            </Link>
          </div>
        </div>
      </section>

      {/* FEATURES */}
      <section className="feature-section">
        <div className="feature">
          <div className="icon">📷</div>
          <h3>Detection</h3>
          <p>Detects components and wiring in real time.</p>
        </div>

        <div className="feature">
          <div className="icon">🧠</div>
          <h3>Smart Guidance</h3>
          <p>Provides clear step-by-step instructions.</p>
        </div>

        <div className="feature">
          <div className="icon">✔</div>
          <h3>Auto Verification</h3>
          <p>Ensures experiment is completed correctly.</p>
        </div>
      </section>

      {/* USER FLOW */}
      <section className="workflow">

        <div className="workflow-left">
          <h2>How to Use</h2>
          <p>
            Complete your experiment in four simple steps using the AI assistant.
          </p>
        </div>

        <div className="workflow-right">

          <div className="stepper">
            <div className="progress-line"></div>

            <Link to="/manual" className="step">
              <div className="step-circle">1</div>
              <span>Read Manual</span>
            </Link>

            <Link to="/experiment" className="step">
              <div className="step-circle">2</div>
              <span>Start Experiment</span>
            </Link>

            <Link to="/upload" className="step">
              <div className="step-circle">3</div>
              <span>Follow Steps</span>
            </Link>

            <div className="step">
              <div className="step-circle">4</div>
              <span>Finish Experiment</span>
            </div>

          </div>

        </div>

      </section>

    </div>
  );
}

export default Home;