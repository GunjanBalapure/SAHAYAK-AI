import { useState, useCallback } from "react";
import { useDropzone } from "react-dropzone";
import { motion } from "framer-motion";
import { FiUploadCloud, FiAlertCircle, FiMail, FiSend, FiFile, FiCheckCircle } from "react-icons/fi";
import { useScholarship } from "../../context/ScholarshipContext";
import { useNavigate } from "react-router-dom";

export default function UploadCard() {
  const [file, setFile] = useState(null);
  const [email, setEmail] = useState("");
  const { uploadPDF, loading, error, setError } = useScholarship();
  const navigate = useNavigate();

  const onDrop = useCallback((acceptedFiles) => {
    if (acceptedFiles.length > 0) {
      setFile(acceptedFiles[0]);
      setError(null);
    }
  }, [setError]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      "application/pdf": [".pdf"],
    },
    multiple: false,
    disabled: loading
  });

  const handleUpload = async () => {
    if (!file) {
      alert("Please upload a scholarship or certificate PDF first.");
      return;
    }

    const success = await uploadPDF(file, email);
    if (success) {
      navigate("/dashboard");
    }
  };

  return (
    <div className="upload-card">
      {error && (
        <div className="error-banner">
          <FiAlertCircle size={20} />
          <span>{error}</span>
        </div>
      )}

      {/* Email Input Field */}
      <div className="email-input-container">
        <label className="email-label" htmlFor="email-input">
          <FiMail style={{ display: "inline", marginRight: "6px", verticalAlign: "middle" }} />
          Recipient Email (Report Delivery)
        </label>
        <div style={{ position: "relative" }}>
          <input
            id="email-input"
            className="email-input-field"
            type="email"
            placeholder="Enter your email (e.g. student@college.edu)"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            disabled={loading}
          />
        </div>
        <p className="email-hint" style={{ fontSize: "12px", color: "#94a3b8", marginTop: "6px", textAlign: "left" }}>
          📬 Your matched scholarships & action plan report will be dispatched via direct SMTP.
        </p>
      </div>

      {/* Dropzone */}
      <div
        {...getRootProps()}
        className={`dropzone ${isDragActive ? "active" : ""} ${loading ? "opacity-50 cursor-not-allowed" : ""}`}
      >
        <input {...getInputProps()} />

        <motion.div
          animate={loading ? {} : {
            y: [0, -8, 0],
          }}
          transition={{
            repeat: Infinity,
            duration: 2.2,
            ease: "easeInOut",
          }}
        >
          <FiUploadCloud className="drop-icon" />
        </motion.div>

        <h3>Upload Academic / Identity PDF</h3>
        <p>Drag & drop your marksheet, fee receipt, or caste certificate</p>
        <span>or click to browse from device</span>
      </div>

      {file && (
        <div className="selected-file" style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: "8px", padding: "10px", background: "rgba(59, 130, 246, 0.12)", border: "1px solid rgba(59, 130, 246, 0.3)", borderRadius: "10px", margin: "12px 0", color: "#60a5fa" }}>
          <FiFile size={18} />
          <span><strong>{file.name}</strong> ({(file.size / 1024).toFixed(1)} KB)</span>
        </div>
      )}

      <button
        onClick={handleUpload}
        disabled={loading || !file}
        className="upload-submit-btn"
        style={{ width: "100%", display: "flex", alignItems: "center", justifyContent: "center", gap: "10px" }}
      >
        {loading ? (
          "Analyzing & Delivering..."
        ) : (
          <>
            <FiSend size={18} />
            <span>Process Document & Send Report</span>
          </>
        )}
      </button>

      <div style={{ marginTop: "16px", fontSize: "12px", color: "#64748b" }}>
        🔒 Multi-Agent OCR • LangGraph • Groq / Gemini AI • Direct SMTP Delivery
      </div>
    </div>
  );
}
