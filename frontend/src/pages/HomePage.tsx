import { useEffect, useState } from "react";
import UploadPanel from "../components/UploadPanel";
import SidebarDocsList from "../components/SidebarDocsList";
import ChatPanel from "../components/ChatPanel";
import { DocumentListResponse, UploadedDocument } from "../api/types";
import { listDocuments } from "../api/client";

export default function HomePage() {
  const [docs, setDocs] = useState<UploadedDocument[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchDocs = async () =>
    {
      try {
        setIsLoading(true);
        setError(null);
        const res: DocumentListResponse = await listDocuments();
        setDocs(res.documents);
      } catch (err: any) {
        setError(err.message || "Failed to load documents");
      } finally {
        setIsLoading(false);
      }
    };

  useEffect(() => {
    fetchDocs();
  }, []);

  return (
    <div className="layout">
      <aside className="sidebar">
        <div className="sidebar-header">
          <h1>Document Q&A</h1>
          <p className="muted">Upload docs and ask questions with citations.</p>
        </div>
        <UploadPanel onUploaded={fetchDocs} />
        <SidebarDocsList docs={docs} isLoading={isLoading} error={error} />
      </aside>
      <main className="main">
        <ChatPanel />
      </main>
    </div>
  );
}
