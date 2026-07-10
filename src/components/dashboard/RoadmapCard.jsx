import { FiTrendingUp } from "react-icons/fi";

export default function RoadmapCard({ roadmap }) {
  const hasRoadmap = roadmap && roadmap.length > 0;

  return (
    <div className="dash-card">
      <h3>
        <FiTrendingUp /> Step-by-Step Action Roadmap
      </h3>

      {!hasRoadmap ? (
        <p className="text-slate-400 text-center">No career planning steps generated yet.</p>
      ) : (
        <div className="roadmap-timeline">
          {roadmap.map((step, index) => (
            <div key={index} className="timeline-item">
              <div className="timeline-marker">
                <span className="w-1.5 h-1.5 bg-blue-400 rounded-full"></span>
              </div>
              <div className="timeline-content">
                <h4 className="timeline-title">
                  <strong>Step {index + 1}:</strong> {step}
                </h4>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
