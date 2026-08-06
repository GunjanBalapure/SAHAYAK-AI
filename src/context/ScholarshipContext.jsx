import { createContext, useContext, useState } from "react";
import api from "../services/api";

const ScholarshipContext = createContext(null);

export const STEPS = [
  { id: 1, label: "OCR Text Extraction", desc: "Reading text from your PDF document..." },
  { id: 2, label: "AI Profile Extraction", desc: "AI parsing student details & credentials..." },
  { id: 3, label: "Scholarship Matching", desc: "Evaluating eligibility criteria..." },
  { id: 4, label: "Roadmap Generation", desc: "LangGraph generating step-by-step action plan..." },
  { id: 5, label: "Email Report Delivery", desc: "Dispatching detailed report via direct SMTP..." }
];

export function ScholarshipProvider({ children }) {
  const [analysisData, setAnalysisData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [currentStep, setCurrentStep] = useState(0);
  const [error, setError] = useState(null);
  const [uploadedFile, setUploadedFile] = useState(null);
  const [userEmail, setUserEmail] = useState("");
  const [emailStatus, setEmailStatus] = useState(null);
  const [resendingEmail, setResendingEmail] = useState(false);

  // Function to simulate step progression alongside the API request
  const runStepSimulation = (cancelRef) => {
    const stepTimes = [1500, 2500, 2000, 2000, 1500]; // milliseconds for each step
    let stepIndex = 0;

    const nextStep = () => {
      if (cancelRef.cancelled) return;
      if (stepIndex < STEPS.length) {
        setCurrentStep(STEPS[stepIndex].id);
        const delay = stepTimes[stepIndex];
        stepIndex++;
        cancelRef.timer = setTimeout(nextStep, delay);
      }
    };

    nextStep();
  };

  const uploadPDF = async (file, email) => {
    setLoading(true);
    setError(null);
    setUploadedFile({ name: file.name, size: file.size });
    setUserEmail(email || "");
    setCurrentStep(1);

    const cancelRef = { cancelled: false, timer: null };
    runStepSimulation(cancelRef);

    const formData = new FormData();
    formData.append("file", file);
    if (email && email.trim()) {
      formData.append("email", email.trim());
    }

    try {
      const response = await api.post("/upload/", formData, {
        headers: {
          "Content-Type": "multipart/form-data",
        },
      });

      // Clear simulation timer
      if (cancelRef.timer) {
        clearTimeout(cancelRef.timer);
      }

      if (response.data && response.data.status === "success") {
        // Fast-forward all steps to complete
        setCurrentStep(STEPS.length + 1);

        // Wait a brief moment so user sees completed checkmarks
        await new Promise((resolve) => setTimeout(resolve, 600));

        setAnalysisData({
          profile: response.data.profile,
          scholarships: response.data.scholarships,
          roadmap: response.data.roadmap,
          filename: response.data.filename,
          email_status: response.data.email_status
        });
        setEmailStatus(response.data.email_status);
        setLoading(false);
        return true;
      } else {
        throw new Error("Failed to process document correctly.");
      }
    } catch (err) {
      cancelRef.cancelled = true;
      if (cancelRef.timer) {
        clearTimeout(cancelRef.timer);
      }

      console.error("Upload Error:", err);
      let errMsg = "An error occurred during document processing. Please ensure the backend is running.";
      if (err.response && err.response.data && err.response.data.detail) {
        errMsg = err.response.data.detail;
      } else if (err.message) {
        errMsg = err.message;
      }
      setError(errMsg);
      setLoading(false);
      return false;
    }
  };

  const resendEmail = async (overrideEmail) => {
    const target = overrideEmail || userEmail;
    if (!target || !target.trim()) {
      throw new Error("Please provide a valid email address.");
    }
    if (!analysisData) {
      throw new Error("No analysis data available to send.");
    }

    setResendingEmail(true);
    try {
      const response = await api.post("/upload/resend-email", {
        email: target.trim(),
        profile: analysisData.profile || {},
        scholarships: analysisData.scholarships || [],
        roadmap: analysisData.roadmap || []
      });

      if (response.data && response.data.status === "success") {
        setEmailStatus(response.data.email_status);
        setUserEmail(target.trim());
        setResendingEmail(false);
        return response.data.email_status;
      } else {
        throw new Error("Failed to resend email.");
      }
    } catch (err) {
      setResendingEmail(false);
      const msg = err.response?.data?.detail || err.message || "Failed to resend email.";
      throw new Error(msg);
    }
  };

  const resetAnalysis = () => {
    setAnalysisData(null);
    setLoading(false);
    setCurrentStep(0);
    setError(null);
    setUploadedFile(null);
    setEmailStatus(null);
  };

  return (
    <ScholarshipContext.Provider
      value={{
        analysisData,
        loading,
        currentStep,
        error,
        uploadedFile,
        userEmail,
        emailStatus,
        resendingEmail,
        uploadPDF,
        resendEmail,
        resetAnalysis,
        setError,
        setUserEmail
      }}
    >
      {children}
    </ScholarshipContext.Provider>
  );
}

export function useScholarship() {
  const context = useContext(ScholarshipContext);
  if (!context) {
    throw new Error("useScholarship must be used within a ScholarshipProvider");
  }
  return context;
}
