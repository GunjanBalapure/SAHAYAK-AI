import { BrowserRouter, Routes, Route } from "react-router-dom";
import { ScholarshipProvider } from "./context/ScholarshipContext";
import LandingPage from "./pages/LandingPage";
import DashboardPage from "./pages/DashboardPage";
import "./styles/index.css";
import "./styles/App.css";

function App() {
  return (
    <ScholarshipProvider>
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<LandingPage />} />
          <Route path="/dashboard" element={<DashboardPage />} />
          {/* Catch-all route redirecting back to home */}
          <Route path="*" element={<LandingPage />} />
        </Routes>
      </BrowserRouter>
    </ScholarshipProvider>
  );
}

export default App;
