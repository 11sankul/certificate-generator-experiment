import React, { useState } from "react";
import FileUpload from "./components/FileUpload";
import ProgressBar from "./components/ProgressBar";
import "./App.css";
import api from "./lib/api";

function App() {
  const [isGenerating, setIsGenerating] = useState(false);
  const [progress, setProgress] = useState(0);
  const [downloadUrl, setDownloadUrl] = useState("");
  const [zipFilename, setZipFilename] = useState("");

  const handleGenerate = async (templateFile, excelFile) => {
    setIsGenerating(true);
    setProgress(0);

    try {
      // Create FormData for file upload
      const formData = new FormData();
      formData.append("template", templateFile);
      formData.append("excel", excelFile);

      // Make API call to generate certificates using Axios
      const { data: result } = await api.post("/generate", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      // Start polling for progress updates
      const progressInterval = setInterval(async () => {
        try {
          const { data: progressData } = await api.get("/progress");
          setProgress(progressData.percent || 0);

          if (progressData.status === "done") {
            clearInterval(progressInterval);
            setIsGenerating(false);
            setProgress(100);
            setDownloadUrl(progressData.download_url);
            setZipFilename(progressData.zip_filename);
          } else if (progressData.status === "error") {
            clearInterval(progressInterval);
            setIsGenerating(false);
            setProgress(0);
            alert("Error generating certificates: " + progressData.error);
          }
        } catch (error) {
          console.error("Error checking progress:", error);
        }
      }, 1000);
    } catch (error) {
      setIsGenerating(false);
      setProgress(0);
      alert("Error generating certificates: " + error.message);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-5xl font-bold text-blue-800 mb-4">
            Certificate Generator
          </h1>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto">
            Generate professional certificates in bulk. Upload your template and
            Excel file to get started.
          </p>
        </div>

        {/* Main Content */}
        <div className="max-w-4xl mx-auto">
          <div className="bg-white rounded-2xl shadow-xl p-8 mb-8">
            <FileUpload
              onGenerate={handleGenerate}
              isGenerating={isGenerating}
            />
          </div>

          {/* Progress Section */}
          {isGenerating && (
            <div className="bg-white rounded-2xl shadow-xl p-8 mb-8">
              <h2 className="text-2xl font-semibold text-blue-800 mb-4">
                Generating Certificates
              </h2>
              <ProgressBar progress={progress} />
              <p className="text-center text-gray-600 mt-4">
                Please wait while we generate your certificates...
              </p>
            </div>
          )}

          {/* Download Section */}
          {downloadUrl && (
            <div className="bg-white rounded-2xl shadow-xl p-8">
              <div className="text-center">
                <h2 className="text-2xl font-semibold text-green-800 mb-4">
                  Certificates Generated Successfully!
                </h2>
                <p className="text-gray-600 mb-6">
                  Your certificates are ready for download.
                </p>
                <a
                  href={`${
                    import.meta.env.VITE_API_URL || "http://localhost:5000"
                  }${downloadUrl}`}
                  download={zipFilename}
                  className="inline-flex items-center px-6 py-3 bg-green-500 text-white rounded-lg hover:bg-green-600 transition-colors font-semibold"
                >
                  <svg
                    className="w-5 h-5 mr-2"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"
                    />
                  </svg>
                  Download ZIP
                </a>
              </div>
            </div>
          )}
        </div>

        {/* Footer */}
        <div className="text-center mt-12">
          <p className="text-gray-500">
            © 2024 Certificate Generator. Built with React and Flask.
          </p>
        </div>
      </div>
    </div>
  );
}

export default App;
