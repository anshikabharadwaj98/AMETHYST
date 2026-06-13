import { create } from 'zustand';
import { 
  type Node, 
  type Edge, 
  type OnNodesChange, 
  type OnEdgesChange,
  applyNodeChanges,
  applyEdgeChanges
} from '@xyflow/react';

// Custom data attributes for legal reasoning graph nodes
export interface LegalNodeData extends Record<string, unknown> {
  label: string;
  description: string;
  category: 'fact' | 'law' | 'entity' | 'chronology';
  citation?: string;
  date?: string; // For chronology nodes
  importance: 'critical' | 'supporting' | 'contextual';
  documentId?: string; // Links back to original PDF/document
  highlightRange?: { start: number; end: number }; // Links back to lines
}

export type CustomNode = Node<LegalNodeData>;

interface GraphState {
  nodes: CustomNode[];
  edges: Edge[];
  selectedNodeId: string | null;
  filters: {
    fact: boolean;
    law: boolean;
    entity: boolean;
    chronology: boolean;
  };
  
  // React Flow integration actions
  setNodes: (nodes: CustomNode[]) => void;
  setEdges: (edges: Edge[]) => void;
  onNodesChange: OnNodesChange<CustomNode>;
  onEdgesChange: OnEdgesChange;
  
  // Workspace interactions
  setSelectedNodeId: (id: string | null) => void;
  toggleFilter: (type: 'fact' | 'law' | 'entity' | 'chronology') => void;
  initializeGraphForCase: (caseId: string) => void;
}

// Mock case node definitions to show off "narrative reconstruction" and "visual reasoning"
const CHEVRON_NODES: CustomNode[] = [
  {
    id: 'node-statute',
    type: 'legalNode',
    position: { x: 300, y: 50 },
    data: {
      label: 'Clean Air Act Amendments of 1977',
      description: 'Congress required States that had not achieved national air quality standards to establish a permit program regulating "new or modified major stationary sources" of air pollution.',
      category: 'law',
      citation: '42 U.S.C. § 7502(b)(6)',
      importance: 'critical',
      documentId: 'doc-chevron-1'
    }
  },
  {
    id: 'node-regulation',
    type: 'legalNode',
    position: { x: 300, y: 180 },
    data: {
      label: 'EPA "Bubble Policy" Regulation',
      description: 'EPA promulgated a regulation allowing states to treat all pollution-emitting devices within a single industrial plant as though they were encased in a single "bubble". A plant could install new equipment without a permit if total emissions didn\'t increase.',
      category: 'law',
      citation: '40 CFR 51.18(j)(1)(i) (1982)',
      importance: 'critical',
      documentId: 'doc-chevron-1'
    }
  },
  {
    id: 'node-dispute',
    type: 'legalNode',
    position: { x: 300, y: 310 },
    data: {
      label: 'NRDC Legal Challenge',
      description: 'Natural Resources Defense Council (NRDC) challenged the bubble concept, arguing that "stationary source" must refer to individual pieces of equipment, not the entire plant.',
      category: 'fact',
      importance: 'critical',
      documentId: 'doc-chevron-2'
    }
  },
  {
    id: 'node-court-appeals',
    type: 'legalNode',
    position: { x: 100, y: 440 },
    data: {
      label: 'D.C. Circuit Ruling',
      description: 'The Court of Appeals set aside the EPA regulations, holding that the bubble concept was inappropriate for a program designed to improve, rather than merely maintain, air quality.',
      category: 'chronology',
      date: '1982-08-17',
      importance: 'supporting',
      documentId: 'doc-chevron-1'
    }
  },
  {
    id: 'node-supreme-opinion',
    type: 'legalNode',
    position: { x: 300, y: 580 },
    data: {
      label: 'Supreme Court Two-Step Doctrine',
      description: 'Justice Stevens outlines the two-step deference framework: 1) Did Congress speak clearly? If so, follow Congress. 2) If Congress was silent or ambiguous, is the agency\'s answer based on a permissible construction?',
      category: 'law',
      citation: '467 U.S. 837, 842-843',
      importance: 'critical',
      documentId: 'doc-chevron-1'
    }
  },
  {
    id: 'node-epa-victory',
    type: 'legalNode',
    position: { x: 500, y: 440 },
    data: {
      label: 'EPA Deference Application',
      description: 'The Supreme Court concluded that Congress did not have a specific intent on the bubble policy, and the EPA\'s regulation was a reasonable policy choice within agency expertise.',
      category: 'fact',
      importance: 'supporting',
      documentId: 'doc-chevron-1'
    }
  }
];

const CHEVRON_EDGES: Edge[] = [
  { id: 'edge-1', source: 'node-statute', target: 'node-regulation', animated: true, label: 'authorizes' },
  { id: 'edge-2', source: 'node-regulation', target: 'node-dispute', label: 'challenged by' },
  { id: 'edge-3', source: 'node-dispute', target: 'node-court-appeals', label: 'appealed to' },
  { id: 'edge-4', source: 'node-court-appeals', target: 'node-supreme-opinion', label: 'overruled by' },
  { id: 'edge-5', source: 'node-regulation', target: 'node-epa-victory', label: 'defines scope' },
  { id: 'edge-6', source: 'node-epa-victory', target: 'node-supreme-opinion', label: 'validated under' }
];

export const useGraphStore = create<GraphState>((set) => ({
  nodes: [],
  edges: [],
  selectedNodeId: null,
  filters: {
    fact: true,
    law: true,
    entity: true,
    chronology: true
  },

  setNodes: (nodes) => set({ nodes }),
  setEdges: (edges) => set({ edges }),

  onNodesChange: (changes) => {
    set((state) => ({
      nodes: applyNodeChanges(changes as any, state.nodes as any) as any
    }));
  },

  onEdgesChange: (changes) => {
    set((state) => ({
      edges: applyEdgeChanges(changes, state.edges)
    }));
  },

  setSelectedNodeId: (id) => set({ selectedNodeId: id }),

  toggleFilter: (type) => {
    set((state) => {
      const nextFilters = { ...state.filters, [type]: !state.filters[type] };
      return { filters: nextFilters };
    });
  },

  initializeGraphForCase: (caseId) => {
    if (caseId === 'case-chevron-v-nrdc') {
      set({
        nodes: CHEVRON_NODES,
        edges: CHEVRON_EDGES,
        selectedNodeId: null
      });
    } else {
      const customNodes: CustomNode[] = [
        {
          id: 'custom-node-1',
          type: 'legalNode',
          position: { x: 250, y: 100 },
          data: {
            label: 'Initial Procedural Dispute',
            description: 'AI detected a fundamental dispute regarding jurisdiction and service of process.',
            category: 'fact',
            importance: 'critical'
          }
        },
        {
          id: 'custom-node-2',
          type: 'legalNode',
          position: { x: 250, y: 280 },
          data: {
            label: 'Applicable Statutory Standard',
            description: 'Federal Rules of Civil Procedure Rule 12(b)(6) standard for failure to state a claim.',
            category: 'law',
            citation: 'Fed. R. Civ. P. 12(b)(6)',
            importance: 'critical'
          }
        }
      ];
      const customEdges: Edge[] = [
        { id: 'custom-edge-1', source: 'custom-node-1', target: 'custom-node-2', label: 'governed by', animated: true }
      ];
      set({
        nodes: customNodes,
        edges: customEdges,
        selectedNodeId: null
      });
    }
  }
}));
