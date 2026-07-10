import Background from "../components/layout/Background";
import Navbar from "../components/layout/Navbar";
import Hero from "../components/layout/Hero";
import UploadCard from "../components/upload/UploadCard";
import LoadingScreen from "../components/loading/LoadingScreen";

export default function LandingPage() {
  return (
    <>
      <Background />
      <LoadingScreen />

      <div className="app">
        <Navbar />
        <Hero />
        <UploadCard />
      </div>
    </>
  );
}
