import { UploadedDocument } from "../api/types";

interface Props {
  docs: UploadedDocument[];
  isLoading: boolean;
  error: string | null;
}

export default function SidebarDocsList({ docs, isLoading, error }: Props) {
  return (
    <div className="card">
      <div className="card-header">Documents</div>
      <div className="card-body doc-list">
        {isLoading && <div className="muted">Loading...</div>}
        {error && <div className="alert error">{error}</div>}
        {!isLoading && !error && docs.length === 0 && (
          <div className="muted">No documents uploaded yet.</div>
        )}
        {!isLoading && !error && docs.length > 0 && (
          <ul>
            {docs.map((doc) => (
              <li key={doc.id}>
                <div className="doc-title">{doc.filename}</div>
                <div className="doc-meta">{(doc.size_bytes / 1024).toFixed(1)} KB</div>
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}
