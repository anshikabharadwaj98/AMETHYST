export type DocumentCategory = 'pleading' | 'exhibit' | 'brief' | 'opinion';

export interface DocumentModel {
  id: string;
  title: string;
  category: DocumentCategory;
  uploadedAt: string;
  contentSnippet: string;
}

export type CaseStatus = 'idle' | 'uploading' | 'processing' | 'ready' | 'error';

export interface CaseModel {
  id: string;
  title: string;
  description: string;
  jurisdiction: string;
  lastUpdated: string;
  documents: DocumentModel[];
  status: CaseStatus;
}
