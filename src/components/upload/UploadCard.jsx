import { useState, useCallback } from "react";
import { useDropzone } from "react-dropzone";
import { motion } from "framer-motion";
import { FiUploadCloud, FiAlertCircle, FiMail, FiSend, FiFile, FiX, FiCheckCircle, FiShield } from "react-icons/fi";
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

  const removeFile = (e) => {
    e.stopPropagation();
    setFile(null);
  };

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
          <FiAlertCircle size={20} className="flex-shrink-0" />
          <span>{error}</span>
        </div>
      )}

      {/* Email Input Field */}
      <div className="email-input-container">
        <label className="email-label" htmlFor="email-input">
          <FiMail className="inline-icon" />
          Recipient Email (Instant Report Delivery)
        </label>
        <div className="email-input-wrapper">
          <input
            id="email-input"
            className="email-input-field"
            type="email"
            placeholder="student@example.com"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            disabled={loading}
          />
        </div>
        <p className="email-hint">
          📬 Your matched scholarships & action plan report will be dispatched directly to your inbox.
        </p>
      </div>

      {/* Dropzone */}
      <div
        {...getRootProps()}
        className={`dropzone ${isDragActive ? "active" : ""} ${loading ? "dropzone-disabled" : ""}`}
      >
        <input {...getInputProps()} />

        <motion.div
          className="drop-icon-wrapper"
          animate={loading ? {} : {
            y: [0, -6, 0],
          }}
          transition={{
            repeat: Infinity,
            duration: 2.5,
            ease: "easeInOut",
          }}
        >
          <FiUploadCloud className="drop-icon" />
        </motion.div>

        <h3 className="dropzone-title">Upload Academic / Identity PDF</h3>
        <p className="dropzone-text">Drag & drop your marksheet, fee receipt, or caste certificate</p>
        <span className="dropzone-browse">or click to browse from device</span>
      </div>

      {file && (
        <div className="selected-file-badge">
          <div className="selected-file-info">
            <FiFile size={18} className="file-icon" />
            <span className="file-name">{file.name}</span>
            <span className="file-size">({(file.size / 1024).toFixed(1)} KB)</span>
          </div>
          <button
            type="button"
            className="remove-file-btn"
            onClick={removeFile}
            title="Remove file"
            disabled={loading}
          >
            <FiX size={16} />
          </button>
        </div>
      )}

      <button
        onClick={handleUpload}
        disabled={loading || !file}
        className="upload-submit-btn"
      >
        {loading ? (
          <span className="btn-content">Analyzing & Delivering...</span>
        ) : (
          <span className="btn-content">
            <FiSend size={18} />
            <span>Process Document & Send Report</span>
          </span>
        )}
      </button>

      <div className="security-badge">
        <FiShield className="inline-icon" />
        <span>Multi-Agent OCR • LangGraph • Groq / Gemini AI • Instant Delivery</span>
      </div>
    </div>
  );
}
