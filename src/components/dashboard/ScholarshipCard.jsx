import {
  FiAward,
  FiCheckSquare,
  FiMinusCircle,
  FiInfo,
} from "react-icons/fi";

export default function ScholarshipCard({ scholarships }) {
  const hasMatches = scholarships && scholarships.length > 0;

  // Format currency in INR
  const formatINR = (value) => {
    if (value === undefined || value === null) return "N/A";

    const num = Number(value);

    if (isNaN(num)) return value;

    return new Intl.NumberFormat("en-IN", {
      style: "currency",
      currency: "INR",
      maximumFractionDigits: 0,
    }).format(num);
  };

  return (
    <div className="dash-card">
      <h3>
        <FiAward /> Scholarship Recommendations (
        {scholarships ? scholarships.length : 0})
      </h3>

      <div className="scholarship-section">
        {!hasMatches ? (
          <div className="empty-scholarship-card">
            <FiInfo className="empty-icon" />

            <h4>No Scholarship Match Yet</h4>

            <p>
              We need a few more student details to accurately recommend
              scholarships. Based on your uploaded document, some important
              information is still unavailable.
            </p>

            <div className="missing-fields">
              <span>Annual Income</span>
              <span>Category</span>
              <span>College Name</span>
              <span>Course</span>
              <span>Academic Year</span>
            </div>

            <small>
              Upload documents such as an Income Certificate, College ID, or
              Scholarship Application Form to improve eligibility matching.
            </small>
          </div>
        ) : (
          <div className="scholarship-list">
            {scholarships.map((s, index) => (
              <div key={s.id || index} className="scholarship-card">
                <div className="scholarship-header">
                  <h4 className="scholarship-title">{s.name}</h4>
                </div>

                <div className="scholarship-badges">
                  <span className="badge">
                    State: {s.state || "N/A"}
                  </span>

                  <span className="badge saffron">
                    Max Income: {formatINR(s.max_income)}
                  </span>

                  <span className="badge green">
                    Category:{" "}
                    {Array.isArray(s.category)
                      ? s.category.join(", ")
                      : s.category || "All"}
                  </span>

                  {s.minority && (
                    <span className="badge saffron">
                      Minority Scholarship
                    </span>
                  )}

                  {s.disability && (
                    <span className="badge green">
                      Disability Support
                    </span>
                  )}
                </div>

                {s.required_documents &&
                  s.required_documents.length > 0 && (
                    <div className="document-checklist">
                      <h5>Required Documents</h5>

                      <div className="checklist-items">
                        {s.required_documents.map((doc, docIdx) => (
                          <div
                            key={docIdx}
                            className="checklist-item"
                          >
                            <FiCheckSquare className="checklist-icon" />
                            <span>{doc}</span>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}