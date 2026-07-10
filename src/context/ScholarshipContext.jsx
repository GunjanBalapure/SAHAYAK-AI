import { createContext, useContext, useState, useEffect } from "react";
import api from "../services/api";

const ScholarshipContext = createContext(null);

export const STEPS = [
  { id: 1, label: "OCR Text Extraction", desc: "Reading text from your PDF..." },
  { id: 2, label: "Profile Extraction", desc: "AI parsing student details..." },
  { id: 3, label: "Scholarship Matching", desc: "Checking eligibility criteria..." },
  { id: 4, label: "Roadmap Generation", desc: "LangGraph generating action steps..." },
  { id: 5, label: "Email Report Delivery", desc: "Triggering email via n8n automation..." }
];

export function ScholarshipProvider({ children }) {
  const [analysisData, setAnalysisData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [currentStep, setCurrentStep] = useState(0);
  const [error, setError] = useState(null);
  const [uploadedFile, setUploadedFile] = useState(null);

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

      // Clear the simulation timer
      if (cancelRef.timer) {
        clearTimeout(cancelRef.timer);
      }

      if (response.data && response.data.status === "success") {
        // Fast-forward all steps to complete
        setCurrentStep(STEPS.length + 1);
        
        // Wait a brief moment so the user sees the completed green checkmarks
        await new Promise((resolve) => setTimeout(resolve, 800));

        setAnalysisData({
          profile: response.data.profile,
          scholarships: response.data.scholarships,
          roadmap: response.data.roadmap,
          filename: response.data.filename
        });
        setLoading(false);
        return true; // Return success to navigate
      } else {
        throw new Error("Failed to extract data correctly from the document.");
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

  const resetAnalysis = () => {
    setAnalysisData(null);
    setLoading(false);
    setCurrentStep(0);
    setError(null);
    setUploadedFile(null);
  };

  return (
    <ScholarshipContext.Provider
      value={{
        analysisData,
        loading,
        currentStep,
        error,
        uploadedFile,
        uploadPDF,
        resetAnalysis,
        setError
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
