import { useRef, useState } from "react";
import { uploadDocuments } from "../api/client";

interface Props {
  onUploaded?: () => void;
}

export default function UploadPanel({ onUploaded }: Props) {
  const inputRef = useRef<HTMLInputElement | null>(null);
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  const handleUpload = async () => {
    const files = inputRef.current?.files;
    if (!files || files.length === 0) {
      setError("Please choose one or more files to upload.");
      return;
    }
    setIsUploading(true);
    setError(null);
    setSuccess(null);

    try {
      const list: File[] = Array.from(files);
      await uploadDocuments(list);
      setSuccess("Uploaded successfully.");
      if (onUploaded) onUploaded();
      if (inputRef.current) inputRef.current.value = "";
    } catch (err: any) {
      setError(err.message || "Upload failed");
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <div className="card">
      <div className="card-header">Upload documents</div>
      <div className="card-body">
        <input ref={inputRef} type="file" multiple accept=".pdf,.docx,.txt,.md" />
        <button className="btn primary" onClick={handleUpload} disabled={isUploading}>
          {isUploading ? "Uploading..." : "Upload"}
        </button>
        {error && <div className="alert error">{error}</div>}
        {success && <div className="alert success">{success}</div>}
      </div>
    </div>
  );
}
