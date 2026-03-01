import React, { useState, useEffect, useRef } from "react";
import "./Manual.css";
import notGateImg from "../assets/Not_gate.jpeg";
import ic7404Img from "../assets/Ic_pin.jpeg";
import intermediateImg from "../assets/Intermediate_wires.jpeg";

function Manual() {
  const [selected, setSelected] = useState(null);
  const detailsRef = useRef(null);

  useEffect(() => {
    if (selected && detailsRef.current) {
      detailsRef.current.scrollIntoView({ behavior: "smooth" });
    }
  }, [selected]);

  return (
    <div className="manual-container">
      <h1 className="main-title">Manual For NOT Gate</h1>

      {/* ================= IMAGE GRID ================= */}

      <div className="image-grid">

        {/* NOT GATE CARD */}
        <div
          className={`image-card ${selected === "not" ? "active" : ""}`}
          onClick={() => setSelected("not")}
        >
          <img src={notGateImg} alt="NOT Gate" />
          <h3>NOT Gate Experiment</h3>
        </div>

        {/* IC CARD */}
        <div
          className={`image-card ${selected === "ic" ? "active" : ""}`}
          onClick={() => setSelected("ic")}
        >
          <img src={ic7404Img} alt="7404 IC Pin" />
          <h3>IC 7404 Pin Details</h3>
        </div>

        {/* INTERMEDIATE WIRES CARD */}
        <div
          className={`image-card ${selected === "wire" ? "active" : ""}`}
          onClick={() => setSelected("wire")}
        >
          <img src={intermediateImg} alt="Intermediate Wires" />
          <h3>Intermediate Wires</h3>
        </div>

      </div>

      {/* ================= NOT GATE DETAILS ================= */}

      {selected === "not" && (
        <div ref={detailsRef} className="details">
          <h2>NOT Gate Using IC 7404</h2>

          <section>
            <h3>Theory</h3>
            <p>
              A NOT gate (Inverter) reverses the input signal.
              If input = 1, output becomes 0.
              If input = 0, output becomes 1.
            </p>
            <p><strong>Boolean Expression:</strong> Y = A̅</p>
          </section>

          <section>
            <h3>Truth Table</h3>
            <table>
              <thead>
                <tr>
                  <th>Input (A)</th>
                  <th>Output (Y)</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td>0</td>
                  <td>1</td>
                </tr>
                <tr>
                  <td>1</td>
                  <td>0</td>
                </tr>
              </tbody>
            </table>
          </section>

          <section>
            <h3>Components Required</h3>
            <ul>
              <li>IC 7404</li>
              <li>Breadboard</li>
              <li>LED</li>
              <li>220Ω Resistor</li>
              <li>5V Power Supply</li>
              <li>Switch</li>
              <li>Connecting (Intermediate) Wires</li>
            </ul>
          </section>

          <section>
            <h3>Procedure</h3>
            <ol>
              <li>Insert IC 7404 on breadboard.</li>
              <li>Connect Pin 14 to +5V.</li>
              <li>Connect Pin 7 to GND.</li>
              <li>Connect input switch to Pin 1.</li>
              <li>Connect LED with 220Ω resistor to Pin 2.</li>
              <li>Apply input and observe inverted output.</li>
            </ol>
          </section>

          <section>
            <h3>Precautions</h3>
            <ol>
              <li>Use correct +5V power supply only.</li>
              <li>Check IC orientation before wiring.</li>
              <li>Do not leave inputs floating.</li>
              <li>Always use resistor with LED.</li>
              <li>Avoid loose connections.</li>
            </ol>
          </section>
        </div>
      )}

      {/* ================= IC 7404 DETAILS ================= */}

      {selected === "ic" && (
        <div ref={detailsRef} className="details">
          <h2>IC 7404 – Hex Inverter</h2>

          <section>
            <h3>About IC 7404</h3>
            <p>
              IC 7404 is a Hex Inverter. It contains 6 independent NOT gates
              inside a 14-pin DIP package.
            </p>
            <p>
              Operating Voltage: +5V <br />
              Technology: TTL
            </p>
          </section>

          <section>
            <h3>Complete Pin Configuration</h3>
            <table>
              <thead>
                <tr>
                  <th>Pin No</th>
                  <th>Function</th>
                </tr>
              </thead>
              <tbody>
                <tr><td>1</td><td>1A – Input Gate 1</td></tr>
                <tr><td>2</td><td>1Y – Output Gate 1</td></tr>
                <tr><td>3</td><td>2A – Input Gate 2</td></tr>
                <tr><td>4</td><td>2Y – Output Gate 2</td></tr>
                <tr><td>5</td><td>3A – Input Gate 3</td></tr>
                <tr><td>6</td><td>3Y – Output Gate 3</td></tr>
                <tr><td>7</td><td>GND</td></tr>
                <tr><td>8</td><td>4Y – Output Gate 4</td></tr>
                <tr><td>9</td><td>4A – Input Gate 4</td></tr>
                <tr><td>10</td><td>5Y – Output Gate 5</td></tr>
                <tr><td>11</td><td>5A – Input Gate 5</td></tr>
                <tr><td>12</td><td>6Y – Output Gate 6</td></tr>
                <tr><td>13</td><td>6A – Input Gate 6</td></tr>
                <tr><td>14</td><td>VCC (+5V)</td></tr>
              </tbody>
            </table>
          </section>
        </div>
      )}

      {/* ================= INTERMEDIATE WIRES DETAILS ================= */}

      {selected === "wire" && (
        <div ref={detailsRef} className="details">
          <h2>Intermediate Wires</h2>

          <section>
            <h3>Definition</h3>
            <p>
              Intermediate wires are jumper wires used to connect two points
              in a circuit temporarily, especially on a breadboard.
            </p>
            <ul>
              <li>They do not amplify.</li>
              <li>They do not process signals.</li>
              <li>They only conduct electricity.</li>
            </ul>
          </section>

          <section>
            <h3>Purpose</h3>
            <ul>
              <li>Power supply → IC</li>
              <li>IC input → Switch</li>
              <li>IC output → LED</li>
              <li>Ground connections</li>
            </ul>
            <p><strong>Example:</strong> Pin 14 → +5V rail</p>
            <p><strong>Example:</strong> Pin 2 → LED</p>
          </section>

          <section>
            <h3>Types</h3>
            <h4>Solid Core</h4>
            <ul>
              <li>Used in breadboards</li>
              <li>Firm and easy to insert</li>
              <li>Example: Pin 1 → Push button</li>
            </ul>

            <h4>Stranded Wire</h4>
            <ul>
              <li>Flexible</li>
              <li>Used for external connections</li>
              <li>Example: Arduino → IC input</li>
            </ul>
          </section>

          <section>
            <h3>Common Mistakes</h3>
            <ul>
              <li>Loose wire → output flickers</li>
              <li>Wrong breadboard row → no connection</li>
            </ul>
          </section>
        </div>
      )}

    </div>
  );
}

export default Manual;