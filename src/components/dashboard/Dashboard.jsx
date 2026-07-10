import ProfileCard from "./ProfileCard";
import ScholarshipCard from "./ScholarshipCard";
import RoadmapCard from "./RoadmapCard";

export default function Dashboard({ data }) {
  if (!data) return null;

  return (
    <div className="dashboard-grid">
      {/* Left Column: Student Details */}
      <ProfileCard profile={data.profile} />

      {/* Right Column: Matched Scholarships and Timeline Roadmap */}
      <div className="dashboard-main-content">
        <ScholarshipCard scholarships={data.scholarships} />
        <RoadmapCard roadmap={data.roadmap} />
      </div>
    </div>
  );
}
