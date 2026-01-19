import "./StatusPanel.css";

function StatusPanel({ status }) {
  return (
    <div className="status-panel">
      Status: <span>{status.toUpperCase()}</span>
    </div>
  );
}

export default StatusPanel;
