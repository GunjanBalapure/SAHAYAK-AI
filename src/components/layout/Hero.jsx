import { motion } from "framer-motion";
import { FiCpu, FiFileText, FiAward, FiMail } from "react-icons/fi";

export default function Hero() {
  return (
    <motion.section
      className="hero"
      initial={{ opacity: 0, y: -25 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.7, ease: "easeOut" }}
    >
      <div className="tag-container">
        <span className="tag-pill">
          <FiCpu className="tag-icon" /> AI Vision OCR
        </span>
        <span className="tag-pill">
          <FiFileText className="tag-icon" /> LangGraph Agent
        </span>
        <span className="tag-pill">
          <FiAward className="tag-icon" /> NSP / State Schemes
        </span>
        <span className="tag-pill">
          <FiMail className="tag-icon" /> Instant Delivery
        </span>
      </div>

      <h1 className="hero-title">
        SAHAYAK <span className="hero-gradient-text">AI</span>
      </h1>

      <h2 className="hero-subtitle">
        India's Intelligent Scholarship Assistant & Career Planner
      </h2>

      <p className="subtitle">
        Upload your academic certificates and marksheets. Our multi-agent AI pipeline extracts your eligibility, discovers 100% matched scholarships, builds a personalized application roadmap, and delivers the full report straight to your email.
      </p>
    </motion.section>
  );
}
