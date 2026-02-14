import React, { useState } from "react";
import axios from "axios";
import "./App.css";

// function App() {
//   const [isDragging, setIsDragging] = useState(false);
//   const [isOverDropzone, setIsOverDropzone] = useState(false);
//   const [uploadedFile, setUploadedFile] = useState(null);
//   const [metadata, setMetadata] = useState(null);
//   const [loading, setLoading] = useState(false);
//   const [cleanedFileUrl, setCleanedFileUrl] = useState(null);

//   const handleDragEnter = (e) => {
//     e.preventDefault();
//     setIsDragging(true);
//   };

//   const handleDragLeave = (e) => {
//     e.preventDefault();
//     setIsDragging(false);
//     setIsOverDropzone(false);
//   };

//   const handleDragOver = (e) => {
//     e.preventDefault();
//   };

//   const handleDrop = (e) => {
//     e.preventDefault();
//     setIsDragging(false);
//     setIsOverDropzone(false);

//     const files = e.dataTransfer.files;
//     if (files.length > 0) {
//       uploadFile(files[0]);
//     }
//   };

//   const uploadFile = async (file) => {
//     const formData = new FormData();
//     formData.append("file", file);

//     setLoading(true);
//     setUploadedFile(null);
//     setMetadata(null);
//     setCleanedFileUrl(null);

//     try {
//       const response = await axios.post("http://127.0.0.1:8000/api/upload/", formData, {
//         headers: { "Content-Type": "multipart/form-data" },
//       });

//       setUploadedFile(response.data);
//       setMetadata(response.data.metadata);
//     } catch (error) {
//       console.error(error);
//       alert("Upload failed: " + (error.response?.data?.error || error.message));
//     } finally {
//       setLoading(false);
//     }
//   };

//   const handleFileSelect = (e) => {
//     if (e.target.files.length > 0) {
//       uploadFile(e.target.files[0]);
//     }
//   };

//   const handleRemoveMetadata = async () => {
//     if (!uploadedFile) return;

//     setLoading(true);
//     try {
//       const response = await axios.post("http://127.0.0.1:8000/api/remove-metadata/", {
//         file_id: uploadedFile.file_id,
//       });

//       if (response.data.success) {
//         setCleanedFileUrl(`http://127.0.0.1:8000${response.data.download_url}`);
//         alert("Metadata removed successfully!");
//       }
//     } catch (error) {
//       console.error(error);
//       alert("Failed to remove metadata: " + (error.response?.data?.error || error.message));
//     } finally {
//       setLoading(false);
//     }
//   };

//   const handleReset = () => {
//     setUploadedFile(null);
//     setMetadata(null);
//     setCleanedFileUrl(null);
//   };

//   const renderMetadataValue = (value) => {
//     if (typeof value === "object" && value !== null) {
//       return (
//         <ul style={{ margin: "5px 0", paddingLeft: "20px" }}>
//           {Object.entries(value).map(([key, val]) => (
//             <li key={key}>
//               <strong>{key}:</strong> {String(val)}
//             </li>
//           ))}
//         </ul>
//       );
//     }
//     return String(value);
//   };

//   return (
//     <div className="app-container">
//       {/* Header */}
//       <header className="header">
//         <h1>🔒 File Metadata Privacy Protection Tool</h1>
//         <p>Scan and remove sensitive metadata from your files</p>
//       </header>

//       {/* Main Content */}
//       <div className="main-content">
//         {!uploadedFile ? (
//           /* Upload Section */
//           <div
//             onDragEnter={handleDragEnter}
//             onDragLeave={handleDragLeave}
//             onDragOver={handleDragOver}
//             onDrop={handleDrop}
//             className={`dropzone-wrapper ${isDragging ? "dragging" : ""}`}
//           >
//             <div
//               onDragEnter={() => setIsOverDropzone(true)}
//               onDragLeave={() => setIsOverDropzone(false)}
//               className={`dropzone ${isOverDropzone ? "over-dropzone" : ""}`}
//             >
//               <div className="upload-icon">📁</div>
//               <h2>Drag & Drop Files Here</h2>
//               <p>or</p>
//               <label className="browse-button">
//                 Browse Files
//                 <input
//                   type="file"
//                   hidden
//                   accept=".pdf,.doc,.docx,image/*"
//                   onChange={handleFileSelect}
//                 />
//               </label>
//               <p className="file-types">
//                 Supported: PDF, DOCX, Images (JPG, PNG, GIF, BMP, TIFF)
//               </p>
//             </div>
//           </div>
//         ) : (
//           /* Results Section */
//           <div className="results-container">
//             {/* File Info Card */}
//             <div className="card">
//               <h2>📄 File Information</h2>
//               <div className="file-info">
//                 <p>
//                   <strong>Filename:</strong> {uploadedFile.filename}
//                 </p>
//                 <p>
//                   <strong>File Type:</strong> {uploadedFile.file_type}
//                 </p>
//                 <p>
//                   <strong>File Size:</strong>{" "}
//                   {(uploadedFile.file_size / 1024).toFixed(2)} KB
//                 </p>
//                 <p>
//                   <strong>Sensitive Data Detected:</strong>{" "}
//                   <span
//                     className={
//                       uploadedFile.has_sensitive_data ? "danger" : "safe"
//                     }
//                   >
//                     {uploadedFile.has_sensitive_data ? "Yes ⚠️" : "No ✓"}
//                   </span>
//                 </p>
//               </div>
//             </div>

//             {/* Transparency Report */}
//             <div className="card transparency-report">
//               <h2>🔍 Transparency Report</h2>
//               <p className="report-subtitle">
//                 Hidden metadata found in your file:
//               </p>

//               {metadata && Object.keys(metadata).length > 0 ? (
//                 <div className="metadata-list">
//                   {Object.entries(metadata).map(([key, value]) => (
//                     <div key={key} className="metadata-item">
//                       <span className="metadata-key">{key}:</span>
//                       <span className="metadata-value">
//                         {renderMetadataValue(value)}
//                       </span>
//                     </div>
//                   ))}
//                 </div>
//               ) : (
//                 <p className="no-metadata">
//                   ✓ No significant metadata found in this file
//                 </p>
//               )}
//             </div>

//             {/* Action Buttons */}
//             <div className="action-buttons">
//               <button
//                 className="btn btn-primary"
//                 onClick={handleRemoveMetadata}
//                 disabled={loading}
//               >
//                 {loading ? "Processing..." : "🗑️ Remove All Metadata"}
//               </button>

//               {cleanedFileUrl && (
//                 <a
//                   href={cleanedFileUrl}
//                   download
//                   className="btn btn-success"
//                 >
//                   ⬇️ Download Cleaned File
//                 </a>
//               )}

//               <button className="btn btn-secondary" onClick={handleReset}>
//                 ↻ Upload Another File
//               </button>
//             </div>
//           </div>
//         )}

//         {loading && (
//           <div className="loading-overlay">
//             <div className="spinner"></div>
//             <p>Processing...</p>
//           </div>
//         )}
//       </div>

//       {/* Footer */}
//       <footer className="footer">
//         <p>
//           🔐 Your privacy matters. All processing happens securely on the
//           server.
//         </p>
//       </footer>
//     </div>
//   );
// }

// export default App;

// function App() {
//   return (
//     <div style={{ 
//       padding: '50px', 
//       fontSize: '24px', 
//       color: 'white',
//       background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
//       minHeight: '100vh'
//     }}>
//       <h1>🔒 Metadata Protection Tool</h1>
//       <p>If you can see this, React is working!</p>
//     </div>
//   );
// }

// export default App;



function App() {
  const [isDragging, setIsDragging] = useState(false);
  const [isOverDropzone, setIsOverDropzone] = useState(false);
  const [uploadedFile, setUploadedFile] = useState(null);
  const [metadata, setMetadata] = useState(null);
  const [loading, setLoading] = useState(false);
  const [cleanedFileUrl, setCleanedFileUrl] = useState(null);

  const handleDragEnter = (e) => {
    e.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = (e) => {
    e.preventDefault();
    setIsDragging(false);
    setIsOverDropzone(false);
  };

  const handleDragOver = (e) => {
    e.preventDefault();
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setIsDragging(false);
    setIsOverDropzone(false);

    const files = e.dataTransfer.files;
    if (files.length > 0) {
      uploadFile(files[0]);
    }
  };

  const uploadFile = async (file) => {
    const formData = new FormData();
    formData.append("file", file);

    setLoading(true);
    setUploadedFile(null);
    setMetadata(null);
    setCleanedFileUrl(null);

    try {
      const response = await axios.post("http://127.0.0.1:8000/api/upload/", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      setUploadedFile(response.data);
      setMetadata(response.data.metadata);
    } catch (error) {
      console.error(error);
      alert("Upload failed: " + (error.response?.data?.error || error.message));
    } finally {
      setLoading(false);
    }
  };

  const handleFileSelect = (e) => {
    if (e.target.files.length > 0) {
      uploadFile(e.target.files[0]);
    }
  };

  const handleRemoveMetadata = async () => {
    if (!uploadedFile) return;

    setLoading(true);
    try {
      const response = await axios.post("http://127.0.0.1:8000/api/remove-metadata/", {
        file_id: uploadedFile.file_id,
      });

      if (response.data.success) {
        setCleanedFileUrl(`http://127.0.0.1:8000${response.data.download_url}`);
        alert("Metadata removed successfully!");
      }
    } catch (error) {
      console.error(error);
      alert("Failed to remove metadata: " + (error.response?.data?.error || error.message));
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setUploadedFile(null);
    setMetadata(null);
    setCleanedFileUrl(null);
  };

  const renderMetadataValue = (value) => {
    if (typeof value === "object" && value !== null) {
      return (
        <ul style={{ margin: "5px 0", paddingLeft: "20px" }}>
          {Object.entries(value).map(([key, val]) => (
            <li key={key}>
              <strong>{key}:</strong> {String(val)}
            </li>
          ))}
        </ul>
      );
    }
    return String(value);
  };

  return (
    <div className="app-container">
      {/* Header */}
      <header className="header">
        <h1>🔒 File Metadata Privacy Protection Tool</h1>
        <p>Scan and remove sensitive metadata from your files</p>
      </header>

      {/* Main Content */}
      <div className="main-content">
        {!uploadedFile ? (
          /* Upload Section */
          <div
            onDragEnter={handleDragEnter}
            onDragLeave={handleDragLeave}
            onDragOver={handleDragOver}
            onDrop={handleDrop}
            className={`dropzone-wrapper ${isDragging ? "dragging" : ""}`}
          >
            <div
              onDragEnter={() => setIsOverDropzone(true)}
              onDragLeave={() => setIsOverDropzone(false)}
              className={`dropzone ${isOverDropzone ? "over-dropzone" : ""}`}
            >
              <div className="upload-icon">📁</div>
              <h2>Drag & Drop Files Here</h2>
              <p>or</p>
              <label className="browse-button">
                Browse Files
                <input
                  type="file"
                  hidden
                  accept=".pdf,.doc,.docx,image/*"
                  onChange={handleFileSelect}
                />
              </label>
              <p className="file-types">
                Supported: PDF, DOCX, Images (JPG, PNG, GIF, BMP, TIFF)
              </p>
            </div>
          </div>
        ) : (
          /* Results Section */
          <div className="results-container">
            {/* File Info Card */}
            <div className="card">
              <h2>📄 File Information</h2>
              <div className="file-info">
                <p>
                  <strong>Filename:</strong> {uploadedFile.filename}
                </p>
                <p>
                  <strong>File Type:</strong> {uploadedFile.file_type}
                </p>
                <p>
                  <strong>File Size:</strong>{" "}
                  {(uploadedFile.file_size / 1024).toFixed(2)} KB
                </p>
                <p>
                  <strong>Sensitive Data Detected:</strong>{" "}
                  <span
                    className={
                      uploadedFile.has_sensitive_data ? "danger" : "safe"
                    }
                  >
                    {uploadedFile.has_sensitive_data ? "Yes ⚠️" : "No ✓"}
                  </span>
                </p>
              </div>
            </div>

            {/* Transparency Report */}
            <div className="card transparency-report">
              <h2>🔍 Transparency Report</h2>
              <p className="report-subtitle">
                Hidden metadata found in your file:
              </p>

              {metadata && Object.keys(metadata).length > 0 ? (
                <div className="metadata-list">
                  {Object.entries(metadata).map(([key, value]) => (
                    <div key={key} className="metadata-item">
                      <span className="metadata-key">{key}:</span>
                      <span className="metadata-value">
                        {renderMetadataValue(value)}
                      </span>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="no-metadata">
                  ✓ No significant metadata found in this file
                </p>
              )}
            </div>

            {/* Action Buttons */}
            <div className="action-buttons">
              <button
                className="btn btn-primary"
                onClick={handleRemoveMetadata}
                disabled={loading}
              >
                {loading ? "Processing..." : "🗑️ Remove All Metadata"}
              </button>

              {cleanedFileUrl && (
                <a
                  href={cleanedFileUrl}download
                  className="btn btn-success"
                >
                  ⬇️ Download Cleaned File
                </a>
              )}

              <button className="btn btn-secondary" onClick={handleReset}>
                ↻ Upload Another File
              </button>
            </div>
          </div>
        )}

        {loading && (
          <div className="loading-overlay">
            <div className="spinner"></div>
            <p>Processing...</p>
          </div>
        )}
      </div>

      {/* Footer */}
      <footer className="footer">
        <p>
          🔐 Your privacy matters. All processing happens securely on the
          server.
        </p>
      </footer>
    </div>
  );
}

export default App;