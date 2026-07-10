import { useState, useCallback } from "react";
import { useDropzone } from "react-dropzone";
import { motion } from "framer-motion";
import { FiUploadCloud, FiAlertCircle } from "react-icons/fi";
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
      setError(null); // Clear errors when a new file is picked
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
      alert("Please select a PDF first.");
      return;
    }

    // Call context uploadPDF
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
          Notification Email (Optional)
        </label>
        <input
          id="email-input"
          className="email-input-field"
          type="email"
          placeholder="Enter email to receive report (e.g. you@example.com)"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          disabled={loading}
        />
      </div>

      {/* Dropzone */}
      <div
        {...getRootProps()}
        className={`dropzone ${isDragActive ? "active" : ""} ${loading ? "opacity-50 cursor-not-allowed" : ""}`}
      >
        <input {...getInputProps()} />

        <motion.div
          animate={loading ? {} : {
            y: [0, -10, 0],
          }}
          transition={{
            repeat: Infinity,
            duration: 2,
            ease: "easeInOut",
          }}
        >
          <FiUploadCloud className="drop-icon" />
        </motion.div>

        <h3>Upload Scholarship PDF</h3>
        <p>Drag & Drop your PDF here</p>
        <span>or click to browse</span>
      </div>

      {file && (
        <div className="selected-file">
          📄 {file.name} ({(file.size / 1024).toFixed(1)} KB)
        </div>
      )}

      <button
        onClick={handleUpload}
        disabled={loading || !file}
      >
        {loading ? "Analyzing..." : "Analyze Scholarship"}
      </button>
    </div>
  );
}
