import { useState } from "react";
import { FiMail, FiCheckCircle, FiSend, FiInfo, FiAlertCircle, FiLoader, FiHelpCircle } from "react-icons/fi";
import { useScholarship } from "../../context/ScholarshipContext";

export default function EmailStatusBanner() {
  const { emailStatus, userEmail, resendEmail, resendingEmail } = useScholarship();
  const [customEmail, setCustomEmail] = useState(userEmail || "");
  const [feedbackMsg, setFeedbackMsg] = useState(null);
  const [feedbackError, setFeedbackError] = useState(false);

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

  const isSent = Boolean(emailStatus?.sent);
  const isSimulated = Boolean(emailStatus?.simulated);
  const hasError = Boolean(emailStatus && !emailStatus.sent && !emailStatus.simulated && emailStatus.message);
  const recipient = emailStatus?.recipient || userEmail;

  return (
    <div className="email-status-card" style={{
      background: isSent
        ? "linear-gradient(135deg, rgba(16, 185, 129, 0.12) 0%, rgba(6, 95, 70, 0.2) 100%)"
        : hasError
        ? "linear-gradient(135deg, rgba(239, 68, 68, 0.12) 0%, rgba(185, 28, 28, 0.2) 100%)"
        : "linear-gradient(135deg, rgba(59, 130, 246, 0.12) 0%, rgba(30, 58, 138, 0.2) 100%)",
      border: isSent
        ? "1px solid rgba(16, 185, 129, 0.35)"
        : hasError
        ? "1px solid rgba(239, 68, 68, 0.35)"
        : "1px solid rgba(59, 130, 246, 0.35)",
      borderRadius: "16px",
      padding: "20px 24px",
      marginBottom: "24px",
      display: "flex",
      flexDirection: "column",
      gap: "14px",
      boxShadow: "0 8px 30px rgba(0, 0, 0, 0.2)"
    }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", flexWrap: "wrap", gap: "12px" }}>
        <div style={{ display: "flex", alignItems: "center", gap: "12px", flex: 1, minWidth: "280px" }}>
          {isSent ? (
            <div style={{ background: "rgba(16, 185, 129, 0.2)", padding: "10px", borderRadius: "12px", color: "#34d399", flexShrink: 0 }}>
              <FiCheckCircle size={24} />
            </div>
          ) : hasError ? (
            <div style={{ background: "rgba(239, 68, 68, 0.2)", padding: "10px", borderRadius: "12px", color: "#f87171", flexShrink: 0 }}>
              <FiAlertCircle size={24} />
            </div>
          ) : isSimulated ? (
            <div style={{ background: "rgba(245, 158, 11, 0.2)", padding: "10px", borderRadius: "12px", color: "#fbbf24", flexShrink: 0 }}>
              <FiInfo size={24} />
            </div>
          ) : (
            <div style={{ background: "rgba(59, 130, 246, 0.2)", padding: "10px", borderRadius: "12px", color: "#60a5fa", flexShrink: 0 }}>
              <FiMail size={24} />
            </div>
          )}

          <div>
            <h4 style={{ margin: 0, fontSize: "16px", fontWeight: "700", color: "#ffffff" }}>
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
            <p style={{ margin: "4px 0 0 0", fontSize: "13px", color: "#cbd5e1", lineHeight: "1.5" }}>
              {isSent
                ? `Full scholarship eligibility report & action roadmap sent to ${recipient}`
                : emailStatus?.message || `Configured recipient: ${recipient || "Not specified"}`}
            </p>
          </div>
        </div>

        {/* Resend / Send Input Group */}
        <div style={{ display: "flex", alignItems: "center", gap: "8px", flexWrap: "wrap" }}>
          <input
            type="email"
            placeholder="recipient@example.com"
            value={customEmail}
            onChange={(e) => setCustomEmail(e.target.value)}
            disabled={resendingEmail}
            style={{
              padding: "8px 14px",
              borderRadius: "8px",
              border: "1px solid rgba(255, 255, 255, 0.18)",
              background: "rgba(0, 0, 0, 0.3)",
              color: "#ffffff",
              fontSize: "13px",
              outline: "none",
              minWidth: "220px"
            }}
          />
          <button
            onClick={handleResend}
            disabled={resendingEmail || !customEmail.trim()}
            style={{
              display: "inline-flex",
              alignItems: "center",
              gap: "6px",
              padding: "8px 16px",
              borderRadius: "8px",
              background: isSent ? "#10b981" : "#3b82f6",
              color: "#ffffff",
              fontWeight: "600",
              fontSize: "13px",
              border: "none",
              cursor: (resendingEmail || !customEmail.trim()) ? "not-allowed" : "pointer",
              opacity: (resendingEmail || !customEmail.trim()) ? 0.6 : 1,
              transition: "all 0.2s ease"
            }}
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
      </div>

      {feedbackMsg && (
        <div style={{
          padding: "8px 12px",
          borderRadius: "8px",
          fontSize: "13px",
          display: "flex",
          alignItems: "center",
          gap: "8px",
          background: feedbackError ? "rgba(239, 68, 68, 0.15)" : "rgba(16, 185, 129, 0.15)",
          color: feedbackError ? "#f87171" : "#34d399",
          border: feedbackError ? "1px solid rgba(239, 68, 68, 0.3)" : "1px solid rgba(16, 185, 129, 0.3)"
        }}>
          {feedbackError ? <FiAlertCircle size={16} /> : <FiCheckCircle size={16} />}
          <span>{feedbackMsg}</span>
        </div>
      )}
    </div>
  );
}
