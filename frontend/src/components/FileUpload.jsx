import React, { useState } from "react";

const FileUpload = ({ onGenerate, isGenerating }) => {
  const [templateFile, setTemplateFile] = useState(null);
  const [excelFile, setExcelFile] = useState(null);

  const handleTemplateChange = (e) => {
    const file = e.target.files[0];
    setTemplateFile(file);
  };

  const handleExcelChange = (e) => {
    const file = e.target.files[0];
    setExcelFile(file);
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (templateFile && excelFile) {
      onGenerate(templateFile, excelFile);
    } else {
      alert("Please select both template and Excel files.");
    }
  };

  const handleClear = () => {
    setTemplateFile(null);
    setExcelFile(null);
  };

  return (
    <div className="space-y-6">
      <h2 className="text-2xl font-semibold text-blue-800 mb-6">
        Upload Files
      </h2>

      <form onSubmit={handleSubmit} className="space-y-6">
        {/* Template File Upload */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Certificate Template (PDF/Image)
          </label>
          <div className="relative">
            <input
              type="file"
              accept=".pdf,.png,.jpg,.jpeg"
              onChange={handleTemplateChange}
              disabled={isGenerating}
              className="block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-lg file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100 disabled:opacity-50"
            />
          </div>
          {templateFile && (
            <p className="mt-2 text-sm text-green-600">
              ✓ {templateFile.name} (
              {(templateFile.size / 1024 / 1024).toFixed(2)} MB)
            </p>
          )}
        </div>

        {/* Excel File Upload */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Excel File with Names (.xlsx)
          </label>
          <div className="relative">
            <input
              type="file"
              accept=".xlsx,.xls"
              onChange={handleExcelChange}
              disabled={isGenerating}
              className="block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-lg file:border-0 file:text-sm file:font-semibold file:bg-green-50 file:text-green-700 hover:file:bg-green-100 disabled:opacity-50"
            />
          </div>
          {excelFile && (
            <p className="mt-2 text-sm text-green-600">
              ✓ {excelFile.name} ({(excelFile.size / 1024 / 1024).toFixed(2)}{" "}
              MB)
            </p>
          )}
        </div>

        {/* Instructions */}
        <div className="bg-blue-50 rounded-lg p-4">
          <h3 className="text-sm font-medium text-blue-800 mb-2">
            Instructions:
          </h3>
          <ul className="text-sm text-blue-700 space-y-1">
            <li>• Upload a PDF template or image for your certificate</li>
            <li>
              • Upload an Excel file (.xlsx) with a "Name" column containing the
              names
            </li>
            <li>
              • The system will generate individual certificates for each name
            </li>
            <li>• Maximum 500 names supported</li>
          </ul>
        </div>

        {/* Action Buttons */}
        <div className="flex justify-center space-x-4">
          <button
            type="button"
            onClick={handleClear}
            disabled={isGenerating}
            className="px-6 py-3 bg-gray-500 text-white rounded-lg hover:bg-gray-600 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
          >
            Clear Files
          </button>

          <button
            type="submit"
            disabled={!templateFile || !excelFile || isGenerating}
            className="px-8 py-3 bg-blue-500 text-white rounded-lg hover:bg-blue-600 transition-colors disabled:opacity-50 disabled:cursor-not-allowed font-semibold"
          >
            {isGenerating ? (
              <div className="flex items-center space-x-2">
                <div className="animate-spin w-4 h-4 border-2 border-white border-t-transparent rounded-full"></div>
                <span>Generating...</span>
              </div>
            ) : (
              "Generate Certificates"
            )}
          </button>
        </div>
      </form>
    </div>
  );
};

export default FileUpload;
