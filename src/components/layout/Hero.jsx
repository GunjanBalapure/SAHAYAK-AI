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
        AI • OCR • LangGraph • n8n
      </p>

      <h1>SAHAYAK AI</h1>

      <h2>
        India's Intelligent Scholarship Assistant
      </h2>

      <p className="subtitle">
        Upload your scholarship documents once.
        Let AI analyze eligibility, discover
        scholarships, generate your roadmap,
        and deliver your report automatically.
      </p>
    </motion.div>
  );
}
