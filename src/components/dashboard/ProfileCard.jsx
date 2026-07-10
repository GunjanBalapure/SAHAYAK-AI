import { FiUser, FiMapPin, FiBookOpen, FiDollarSign, FiAward, FiInfo } from "react-icons/fi";

export default function ProfileCard({ profile }) {
  if (!profile) return null;

  // Format currency in INR
  const formatINR = (value) => {
    if (value === undefined || value === null) return "N/A";
    const num = Number(value);
    if (isNaN(num)) return value;
    return new Intl.NumberFormat("en-IN", {
      style: "currency",
      currency: "INR",
      maximumFractionDigits: 0
    }).format(num);
  };

  // Helper for displaying boolean values as flags
  const renderStatusBadge = (val, label) => {
    if (val === true || val === "true" || val === "Yes") {
      return <span className="badge green">{label}</span>;
    }
    return null;
  };

  const nameInitials = profile.full_name
    ? profile.full_name.split(" ").map(n => n[0]).join("").slice(0, 2).toUpperCase()
    : "ST";

  return (
    <div className="dash-card">
      <h3>
        <FiUser /> Student Profile
      </h3>

      <div className="profile-info">
        <div className="profile-header">
          <div className="profile-avatar">{nameInitials}</div>
          <div className="profile-meta">
            <h4>{profile.full_name || "Unknown Student"}</h4>
            <p>
              {profile.gender || "Gender: N/A"} • {profile.age ? `${profile.age} Years Old` : "Age: N/A"}
            </p>
          </div>
        </div>

        <div className="profile-details-grid">
          <div className="detail-item">
            <span className="detail-label">
              <FiBookOpen style={{ display: "inline", marginRight: "5px" }} /> College & Education
            </span>
            <span className="detail-value">
              {profile.college || "N/A"}
              {profile.course && ` (${profile.course})`}
              {profile.year && `, ${profile.year}`}
            </span>
          </div>

          <div className="detail-item">
            <span className="detail-label">
              <FiMapPin style={{ display: "inline", marginRight: "5px" }} /> Domicile State
            </span>
            <span className="detail-value">
              {profile.domicile_state || "N/A"}
              {profile.district && `, ${profile.district}`}
            </span>
          </div>

          <div className="detail-item">
            <span className="detail-label">
              <FiDollarSign style={{ display: "inline", marginRight: "5px" }} /> Annual Income
            </span>
            <span className="detail-value">{formatINR(profile.annual_income)}</span>
          </div>

          <div className="detail-item">
            <span className="detail-label">
              <FiAward style={{ display: "inline", marginRight: "5px" }} /> Category
            </span>
            <span className="detail-value">{profile.category || "OPEN"}</span>
          </div>

          {/* Special Status Badges */}
          {(profile.disability || profile.minority) && (
            <div className="detail-item">
              <span className="detail-label">
                <FiInfo style={{ display: "inline", marginRight: "5px" }} /> Special Criteria
              </span>
              <div className="detail-badge-group">
                {renderStatusBadge(profile.disability, "Disability Support Eligible")}
                {renderStatusBadge(profile.minority, "Minority Support Eligible")}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
