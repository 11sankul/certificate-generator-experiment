import React from "react";

const ProgressBar = ({ progress }) => {
  return (
    <div className="w-full">
      {/* Progress Bar Container */}
      <div className="w-full bg-gray-200 rounded-full overflow-hidden h-4">
        <div
          className="h-full bg-gradient-to-r from-blue-500 to-blue-600 rounded-full transition-all duration-300 ease-out relative"
          style={{ width: `${Math.min(100, Math.max(0, progress))}%` }}
        >
          {/* Animated shine effect */}
          <div className="absolute inset-0 bg-gradient-to-r from-transparent via-white to-transparent opacity-30 animate-pulse"></div>
        </div>
      </div>

      {/* Progress Text */}
      <div className="flex justify-between items-center mt-2">
        <span className="text-gray-600">Progress</span>
        <span className="font-semibold text-blue-600">
          {Math.round(progress)}%
        </span>
      </div>

      {/* Progress Steps */}
      {progress > 0 && (
        <div className="mt-4 space-y-2">
          <div className="flex items-center space-x-2">
            <div
              className={`w-3 h-3 rounded-full ${
                progress >= 25 ? "bg-green-500" : "bg-gray-300"
              }`}
            ></div>
            <span className="text-sm text-gray-600">Processing files</span>
          </div>

          <div className="flex items-center space-x-2">
            <div
              className={`w-3 h-3 rounded-full ${
                progress >= 50 ? "bg-green-500" : "bg-gray-300"
              }`}
            ></div>
            <span className="text-sm text-gray-600">
              Generating certificates
            </span>
          </div>

          <div className="flex items-center space-x-2">
            <div
              className={`w-3 h-3 rounded-full ${
                progress >= 75 ? "bg-green-500" : "bg-gray-300"
              }`}
            ></div>
            <span className="text-sm text-gray-600">Creating ZIP archive</span>
          </div>

          <div className="flex items-center space-x-2">
            <div
              className={`w-3 h-3 rounded-full ${
                progress >= 100 ? "bg-green-500" : "bg-gray-300"
              }`}
            ></div>
            <span className="text-sm text-gray-600">Finalizing</span>
          </div>
        </div>
      )}
    </div>
  );
};

export default ProgressBar;
