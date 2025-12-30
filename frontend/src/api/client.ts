import { ChatAnswer, ChatQuestion, DocumentListResponse } from "./types";

const baseUrl =
  (import.meta as any)?.env?.VITE_API_BASE_URL ||
  "http://127.0.0.1:8000";

export async function uploadDocuments(
  files: File[],
  collectionId = "default"
): Promise<DocumentListResponse> {
  const formData = new FormData();
  files.forEach((file) => formData.append("files", file));
  formData.append("collection_id", collectionId);

  const res = await fetch(`${baseUrl}/api/v1/documents/upload`, {
    method: "POST",
    body: formData,
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(text || "Failed to upload documents");
  }

  return res.json();
}

export async function listDocuments(collectionId = "default"): Promise<DocumentListResponse> {
  const res = await fetch(`${baseUrl}/api/v1/documents?collection_id=${collectionId}`);
  if (!res.ok) {
    const text = await res.text();
    throw new Error(text || "Failed to list documents");
  }
  return res.json();
}

export async function askQuestion(payload: ChatQuestion): Promise<ChatAnswer> {
  const res = await fetch(`${baseUrl}/api/v1/chat/ask`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(text || "Chat request failed");
  }

  return res.json();
}

export async function resetConversation(sessionId: string): Promise<void> {
  await fetch(`${baseUrl}/api/v1/chat/reset`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ session_id: sessionId }),
  });
}
