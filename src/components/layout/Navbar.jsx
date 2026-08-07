import { useState } from "react";
import { FaRobot } from "react-icons/fa";
import { FiMenu, FiX, FiCheckCircle } from "react-icons/fi";
import { Link } from "react-router-dom";

export default function Navbar() {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  return (
    <header className="navbar-wrapper">
      <nav className="navbar">
        <Link to="/" className="logo">
          <div className="logo-icon-wrapper">
            <FaRobot />
          </div>
          <span className="logo-text">SAHAYAK <span className="logo-accent">AI</span></span>
        </Link>

        {/* Desktop Links */}
        <div className="nav-links desktop-nav">
          <Link to="/" className="nav-link active">Home</Link>
          <a href="#features" onClick={(e) => e.preventDefault()} className="nav-link">Features</a>
          <a href="#about" onClick={(e) => e.preventDefault()} className="nav-link">About</a>
          <div className="nav-status-badge">
            <span className="pulse-dot"></span>
            <span>AI Live</span>
          </div>
        </div>

        {/* Mobile Hamburger Toggle */}
        <button
          className="mobile-menu-btn"
          onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
          aria-label="Toggle navigation menu"
        >
          {mobileMenuOpen ? <FiX size={22} /> : <FiMenu size={22} />}
        </button>
      </nav>

      {/* Mobile Drawer / Dropdown */}
      {mobileMenuOpen && (
        <div className="mobile-nav-drawer animate-slideDown">
          <Link to="/" className="mobile-nav-link" onClick={() => setMobileMenuOpen(false)}>
            Home
          </Link>
          <a href="#features" onClick={(e) => { e.preventDefault(); setMobileMenuOpen(false); }} className="mobile-nav-link">
            Features
          </a>
          <a href="#about" onClick={(e) => { e.preventDefault(); setMobileMenuOpen(false); }} className="mobile-nav-link">
            About Sahayak
          </a>
          <div className="mobile-nav-status">
            <span className="pulse-dot"></span>
            <span>AI Multi-Agent Pipeline Online</span>
          </div>
        </div>
      )}
    </header>
  );
}
