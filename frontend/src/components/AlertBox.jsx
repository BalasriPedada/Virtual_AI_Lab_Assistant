import "./AlertBox.css";

function AlertBox({ status, message }) {
  return (
    <div className={`alert-box ${status}`}>
      {message}
    </div>
  );
}

export default AlertBox;
