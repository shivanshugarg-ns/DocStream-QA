export interface UploadedDocument {
  id: string;
  filename: string;
  size_bytes: number;
  collection_id: string;
}

export interface DocumentListResponse {
  documents: UploadedDocument[];
}

export interface ChatQuestion {
  session_id: string;
  question: string;
  collection_id?: string;
}

export interface SourceCitation {
  source: string;
  file_path?: string;
  page?: number;
  snippet?: string;
}

export interface ChatAnswer {
  session_id: string;
  question: string;
  answer: string;
  citations: SourceCitation[];
}
