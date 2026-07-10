import { FaRobot } from "react-icons/fa";
import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <nav className="navbar">
      <Link to="/" className="logo">
        <FaRobot />
        <span>SAHAYAK AI</span>
      </Link>

      <div className="nav-links">
        <Link to="/">Home</Link>
        <a href="#features" onClick={(e) => e.preventDefault()}>Features</a>
        <a href="#about" onClick={(e) => e.preventDefault()}>About</a>
      </div>
    </nav>
  );
}
