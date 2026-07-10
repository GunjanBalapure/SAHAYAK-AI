import { useScholarship, STEPS } from "../../context/ScholarshipContext";
import { FiCheck, FiLoader } from "react-icons/fi";

export default function LoadingScreen() {
  const { currentStep, loading } = useScholarship();

  if (!loading) return null;

  return (
    <div className="loading-overlay">
      <div className="loading-container">
        <div className="loading-spinner-wrapper">
          <FiLoader className="loading-spinner text-blue-500 text-5xl animate-spin mx-auto" />
        </div>

        <h3>Analyzing Scholarship Documents</h3>
        <p className="loading-subtext">
          Our AI pipeline is processing your profile to find matching scholarship opportunities.
        </p>

        <div className="loading-steps">
          {STEPS.map((step) => {
            const isCompleted = currentStep > step.id;
            const isActive = currentStep === step.id;
            
            let statusClass = "";
            if (isCompleted) statusClass = "completed";
            else if (isActive) statusClass = "active";

            return (
              <div key={step.id} className={`loading-step ${statusClass}`}>
                <div className="step-indicator">
                  {isCompleted ? (
                    <FiCheck className="text-emerald-400 font-bold" />
                  ) : isActive ? (
                    <span className="w-1.5 h-1.5 bg-[#64c8ff] rounded-full animate-ping"></span>
                  ) : (
                    <span>{step.id}</span>
                  )}
                </div>
                <div className="step-info">
                  <div className="step-label">{step.label}</div>
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
