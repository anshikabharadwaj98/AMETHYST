import { create } from 'zustand';

export interface LegalDocument {
  id: string;
  title: string;
  category: 'pleading' | 'exhibit' | 'brief' | 'opinion';
  uploadedAt: string;
  contentSnippet: string;
}

export interface LegalCase {
  id: string;
  title: string;
  description: string;
  jurisdiction: string;
  lastUpdated: string;
  documents: LegalDocument[];
  status: 'idle' | 'uploading' | 'processing' | 'ready' | 'error';
}

interface CaseState {
  cases: LegalCase[];
  activeCaseId: string | null;
  loading: boolean;
  uploadProgress: number;
  setActiveCaseId: (id: string | null) => void;
  fetchCases: () => Promise<void>;
  createCase: (title: string, description: string, files: File[]) => Promise<string>;
  deleteCase: (id: string) => void;
}

// Initial mock data reflecting the "understanding over information overload" theme
const MOCK_CASES: LegalCase[] = [
  {
    id: 'case-chevron-v-nrdc',
    title: 'Chevron U.S.A., Inc. v. Natural Resources Defense Council, Inc.',
    description: 'Deciding issues of agency statutory interpretation, setting the precedent of administrative deference.',
    jurisdiction: 'United States Supreme Court',
    lastUpdated: '2026-05-25',
    status: 'ready',
    documents: [
      {
        id: 'doc-chevron-1',
        title: 'Supreme Court Opinion (467 U.S. 837)',
        category: 'opinion',
        uploadedAt: '2026-05-25T10:00:00Z',
        contentSnippet: 'When a court reviews an agency\'s construction of the statute which it administers, it is confronted with two questions...'
      },
      {
        id: 'doc-chevron-2',
        title: 'Petition for Writ of Certiorari',
        category: 'brief',
        uploadedAt: '2026-05-25T10:05:00Z',
        contentSnippet: 'Whether the Clean Air Act requirements for state implementation plans require administrative agencies to adopt...'
      }
    ]
  },
  {
    id: 'case-miranda-v-arizona',
    title: 'Miranda v. Arizona',
    description: 'Landmark decision concerning constitutional warnings given upon custodial interrogation by police.',
    jurisdiction: 'United States Supreme Court',
    lastUpdated: '2026-05-20',
    status: 'ready',
    documents: [
      {
        id: 'doc-miranda-1',
        title: 'Supreme Court Opinion (384 U.S. 436)',
        category: 'opinion',
        uploadedAt: '2026-05-20T09:12:00Z',
        contentSnippet: 'Prior to any questioning, the person must be warned that he has a right to remain silent, that any statement...'
      }
    ]
  }
];

export const useCaseStore = create<CaseState>((set) => ({
  cases: MOCK_CASES,
  activeCaseId: null,
  loading: false,
  uploadProgress: 0,

  setActiveCaseId: (id) => set({ activeCaseId: id }),

  fetchCases: async () => {
    set({ loading: true });
    // Simulate API fetch delay
    await new Promise((resolve) => setTimeout(resolve, 800));
    set({ loading: false });
  },

  createCase: async (title, description, files) => {
    set({ loading: true, uploadProgress: 10 });
    
    // Simulate steps of legal document processing (upload -> chunking -> vector db -> node graph)
    const newId = `case-${Date.now()}`;
    const newCase: LegalCase = {
      id: newId,
      title,
      description,
      jurisdiction: 'District Court of Delaware',
      lastUpdated: new Date().toISOString().split('T')[0],
      status: 'uploading',
      documents: files.map((file, index) => ({
        id: `doc-${newId}-${index}`,
        title: file.name,
        category: 'brief',
        uploadedAt: new Date().toISOString(),
        contentSnippet: `Uploaded document: ${file.name}. Initializing document understanding models...`
      }))
    };

    set((state) => ({
      cases: [newCase, ...state.cases],
      activeCaseId: newId,
    }));

    // Simulate progress
    const steps = [25, 50, 75, 90, 100];
    for (const progress of steps) {
      await new Promise((resolve) => setTimeout(resolve, 500));
      set({ uploadProgress: progress });
    }

    set((state) => ({
      uploadProgress: 100,
      loading: false,
      cases: state.cases.map((c) =>
        c.id === newId ? { ...c, status: 'ready' } : c
      ),
    }));

    return newId;
  },

  deleteCase: (id) => {
    set((state) => ({
      cases: state.cases.filter((c) => c.id !== id),
      activeCaseId: state.activeCaseId === id ? null : state.activeCaseId,
    }));
  },
}));
export const getActiveCase = (state: CaseState) => 
  state.cases.find((c) => c.id === state.activeCaseId) || null;
