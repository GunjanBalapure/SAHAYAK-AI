import { motion } from "framer-motion";

export default function Hero() {
  return (
    <motion.div
      className="hero"
      initial={{ opacity: 0, y: -30 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.8 }}
    >
      <p className="tag">
        AI OCR • LangGraph • Groq / Gemini • SMTP Delivery
      </p>

      <h1>SAHAYAK AI</h1>

      <h2>
        India's Intelligent Scholarship Assistant
      </h2>

      <p className="subtitle">
        Upload your academic certificates and scholarship documents.
        Our multi-agent AI pipeline extracts your profile, matches verified
        scholarships, creates an actionable roadmap, and delivers a complete
        report directly to your email.
      </p>
    </motion.div>
  );
}
