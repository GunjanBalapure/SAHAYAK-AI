import { useNavigate } from "react-router-dom";
import { useScholarship } from "../context/ScholarshipContext";
import Background from "../components/layout/Background";
import Navbar from "../components/layout/Navbar";
import Dashboard from "../components/dashboard/Dashboard";
import { FiArrowLeft, FiAlertCircle, FiFileText } from "react-icons/fi";

export default function DashboardPage() {
  const { analysisData, resetAnalysis } = useScholarship();
  const navigate = useNavigate();

  const handleBack = () => {
    resetAnalysis();
    navigate("/");
  };

  const hasData = !!analysisData;

  return (
    <>
      <Background />

      <div className="app" style={{ justifyContent: "flex-start", gap: "20px", minHeight: "100vh" }}>
        <Navbar />

        <div className="dashboard-container">
          {/* Header with Back button */}
          <div className="dashboard-header">
            <button className="back-btn" onClick={handleBack}>
              <FiArrowLeft /> Back to Upload
            </button>
            <div className="dashboard-title" style={{ textAlign: "right" }}>
              <h1>Analysis Dashboard</h1>
              {hasData && (
                <p style={{ display: "flex", alignItems: "center", gap: "5px", justifyContent: "flex-end" }}>
                  <FiFileText /> {analysisData.filename || "scholarship_doc.pdf"}
                </p>
              )}
            </div>
          </div>

          {/* Empty State vs Dashboard */}
          {!hasData ? (
            <div className="empty-state dash-card">
              <FiAlertCircle className="empty-icon" />
              <h2>No analysis data found</h2>
              <p>
                Please upload a scholarship document first so our AI pipeline can extract your details, match eligibility, and generate your career planning roadmap.
              </p>
              <button onClick={() => navigate("/")}>Go to Upload</button>
            </div>
          ) : (
            <Dashboard data={analysisData} />
          )}
        </div>
      </div>
    </>
  );
}
