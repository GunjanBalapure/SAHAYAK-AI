import { useState } from "react";
import { FiMail, FiCheckCircle, FiSend, FiInfo, FiAlertCircle, FiLoader, FiPrinter, FiCopy, FiCheck } from "react-icons/fi";
import { useScholarship } from "../../context/ScholarshipContext";

export default function EmailStatusBanner() {
  const { emailStatus, userEmail, resendEmail, resendingEmail, analysisData } = useScholarship();
  const [customEmail, setCustomEmail] = useState(userEmail || "");
  const [feedbackMsg, setFeedbackMsg] = useState(null);
  const [feedbackError, setFeedbackError] = useState(false);
  const [copied, setCopied] = useState(false);

  const handleResend = async () => {
    const emailToUse = customEmail || userEmail;
    if (!emailToUse || !emailToUse.trim()) {
      setFeedbackError(true);
      setFeedbackMsg("Please enter a valid email address.");
      return;
    }

    try {
      setFeedbackError(false);
      setFeedbackMsg(null);
      const res = await resendEmail(emailToUse);
      if (res && res.sent) {
        setFeedbackMsg(`Report delivered successfully to ${res.recipient}!`);
      } else if (res && res.simulated) {
        setFeedbackMsg(`Simulation active: Report prepared for ${res.recipient}.`);
      } else {
        setFeedbackMsg(res?.message || "Delivery attempted.");
      }
    } catch (err) {
      setFeedbackError(true);
      setFeedbackMsg(err.message || "Failed to deliver email.");
    }
  };

  const handlePrint = () => {
    window.print();
  };

  const handleCopyRoadmap = () => {
    if (!analysisData) return;
    const roadmapText = (analysisData.roadmap || []).map((step, idx) => `${idx + 1}. ${step}`).join("\n");
    const fullText = `🎓 SAHAYAK AI SCHOLARSHIP REPORT\nCandidate: ${analysisData.profile?.full_name || "Student"}\nCategory: ${analysisData.profile?.category || "N/A"}\nAnnual Income: ₹${analysisData.profile?.annual_income || "N/A"}\n\nMatched Scholarships (${analysisData.scholarships?.length || 0}):\n${(analysisData.scholarships || []).map(s => `- ${s.name} (Max Income: ₹${s.max_income || "N/A"})`).join("\n")}\n\nAction Roadmap:\n${roadmapText}`;

    navigator.clipboard.writeText(fullText);
    setCopied(true);
    setTimeout(() => setCopied(false), 2500);
  };

  const isSent = Boolean(emailStatus?.sent);
  const isSimulated = Boolean(emailStatus?.simulated);
  const hasError = Boolean(emailStatus && !emailStatus.sent && !emailStatus.simulated && emailStatus.message);
  const recipient = emailStatus?.recipient || userEmail;

  return (
    <div className={`email-status-card ${isSent ? "email-status-success" : hasError ? "email-status-error" : "email-status-default"}`}>
      <div className="email-status-header">
        <div className="email-status-info">
          <div className="email-status-icon-wrapper">
            {isSent ? (
              <FiCheckCircle size={22} className="text-emerald-400" />
            ) : hasError ? (
              <FiAlertCircle size={22} className="text-rose-400" />
            ) : isSimulated ? (
              <FiInfo size={22} className="text-amber-400" />
            ) : (
              <FiMail size={22} className="text-blue-400" />
            )}
          </div>

          <div className="email-status-text">
            <h4 className="email-status-title">
              {isSent
                ? "Email Report Dispatched Successfully 🎓"
                : hasError
                ? "Email Delivery Notice"
                : isSimulated
                ? "Email Report Ready (Simulation Mode)"
                : recipient
                ? `Delivery Recipient: ${recipient}`
                : "Deliver Report to Email"}
            </h4>
            <p className="email-status-desc">
              {isSent
                ? `Full scholarship eligibility report & action roadmap sent to ${recipient}`
                : emailStatus?.message || `Configured recipient: ${recipient || "Not specified"}`}
            </p>
          </div>
        </div>

        {/* Action Controls & Input */}
        <div className="email-action-controls">
          <div className="email-input-group">
            <input
              type="email"
              placeholder="recipient@example.com"
              value={customEmail}
              onChange={(e) => setCustomEmail(e.target.value)}
              disabled={resendingEmail}
              className="email-resend-input"
            />
            <button
              onClick={handleResend}
              disabled={resendingEmail || !customEmail.trim()}
              className="email-send-btn"
            >
              {resendingEmail ? (
                <>
                  <FiLoader className="animate-spin" size={14} />
                  <span>Sending...</span>
                </>
              ) : (
                <>
                  <FiSend size={14} />
                  <span>{isSent ? "Resend" : "Send Report"}</span>
                </>
              )}
            </button>
          </div>

          {/* Print & Copy Action Pills */}
          <div className="email-extra-actions">
            <button onClick={handlePrint} className="secondary-action-btn" title="Print or Save as PDF">
              <FiPrinter size={14} />
              <span>Print / PDF</span>
            </button>
            <button onClick={handleCopyRoadmap} className="secondary-action-btn" title="Copy Full Report to Clipboard">
              {copied ? <FiCheck size={14} className="text-emerald-400" /> : <FiCopy size={14} />}
              <span>{copied ? "Copied!" : "Copy Report"}</span>
            </button>
          </div>
        </div>
      </div>

      {feedbackMsg && (
        <div className={`feedback-alert ${feedbackError ? "feedback-alert-error" : "feedback-alert-success"}`}>
          {feedbackError ? <FiAlertCircle size={16} /> : <FiCheckCircle size={16} />}
          <span>{feedbackMsg}</span>
        </div>
      )}
    </div>
  );
}
