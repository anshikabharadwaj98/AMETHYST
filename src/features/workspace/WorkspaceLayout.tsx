import React, { useEffect, useState, useMemo } from 'react';
import { useRouter } from 'next/navigation';
import { useCaseStore, getActiveCase } from '@/stores/caseStore';
import { useGraphStore } from '@/stores/graphStore';
import { useAuthStore } from '@/features/auth/authStore';
import { ReasoningMap } from '@/features/graph/ReasoningMap';
import { Button } from '@/components/ui/Button';
import { Card } from '@/components/ui/Card';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  Scale, 
  ChevronLeft, 
  Filter, 
  FileText, 
  Sparkles, 
  User, 
  LogOut
} from 'lucide-react';

export const WorkspaceLayout: React.FC = () => {
  const router = useRouter();
  const activeCase = useCaseStore(getActiveCase);
  const { activeCaseId, setActiveCaseId } = useCaseStore();
  const { user, signOut } = useAuthStore();
  const { 
    nodes,
    selectedNodeId, 
    filters, 
    toggleFilter, 
    initializeGraphForCase,
    setSelectedNodeId
  } = useGraphStore();

  const [activeDocTab, setActiveDocTab] = useState<string>('');
  const [leftPanelExpanded, setLeftPanelExpanded] = useState<boolean>(true);

  // Load graph nodes whenever active case changes
  useEffect(() => {
    if (activeCaseId) {
      initializeGraphForCase(activeCaseId);
    }
  }, [activeCaseId, initializeGraphForCase]);

  // Set default active document
  useEffect(() => {
    if (activeCase && activeCase.documents.length > 0) {
      setActiveDocTab(activeCase.documents[0].id);
    }
  }, [activeCase]);

  // Resolve selected node metadata
  const selectedNode = useMemo(() => {
    if (!selectedNodeId) return null;
    return nodes.find(n => n.id === selectedNodeId) || null;
  }, [selectedNodeId, nodes]);

  const activeDoc = activeCase?.documents.find(d => d.id === activeDocTab) || null;

  const handleBackToLibrary = () => {
    setActiveCaseId(null);
    router.push('/');
  };

  return (
    <div className="flex h-screen w-screen flex-col bg-bg-base text-fg-base overflow-hidden">
      {/* Navigation Top Header */}
      <header className="flex h-14 items-center justify-between border-b border-border-muted bg-bg-panel/40 px-6 backdrop-blur-md">
        <div className="flex items-center gap-4">
          <Button variant="ghost" size="sm" onClick={handleBackToLibrary} className="px-2">
            <ChevronLeft className="h-4 w-4 mr-1" />
            Library
          </Button>
          <div className="h-4 w-px bg-border-muted" />
          <div className="flex items-center gap-2">
            <Scale className="h-5 w-5 text-accent-primary" />
            <span className="font-display font-semibold tracking-wider text-xs md:text-sm truncate max-w-[200px] md:max-w-md">
              {activeCase?.title || 'WORKSPACE'}
            </span>
          </div>
        </div>

        {/* Global Toolbar and Session info */}
        <div className="flex items-center gap-4">
          <div className="hidden sm:flex items-center gap-1.5 rounded-full border border-border-muted bg-white/[0.01] px-2.5 py-1 text-[10px] font-mono text-fg-dim">
            <User className="h-3 w-3 text-accent-primary" />
            <span>{user?.email || 'Guest sandbox'}</span>
          </div>
          <Button variant="ghost" size="sm" onClick={signOut} className="text-fg-dim hover:text-accent-secondary">
            <LogOut className="h-3.5 w-3.5 mr-1" />
            Sign Out
          </Button>
        </div>
      </header>

      {/* Main Workspace Layout Grid */}
      <div className="flex flex-1 overflow-hidden relative">
        
        {/* LEFT COLUMN: Legal Document Workspace & Text Reader */}
        <AnimatePresence initial={false}>
          {leftPanelExpanded && (
            <motion.div
              initial={{ width: 0, opacity: 0 }}
              animate={{ width: '40vw', opacity: 1 }}
              exit={{ width: 0, opacity: 0 }}
              transition={{ duration: 0.35, ease: [0.16, 1, 0.3, 1] }}
              className="h-full border-r border-border-muted bg-bg-panel/20 flex flex-col overflow-hidden contain-layout"
            >
              {/* Document Header tab navigation */}
              <div className="flex h-11 border-b border-border-muted bg-bg-panel/40 overflow-x-auto custom-scrollbar items-end px-4">
                {activeCase?.documents.map((doc) => (
                  <button
                    key={doc.id}
                    onClick={() => setActiveDocTab(doc.id)}
                    className={`flex items-center gap-1.5 px-3 py-2 text-xs font-medium border-b-2 transition-all ${
                      activeDocTab === doc.id
                        ? 'border-accent-primary text-fg-base bg-white/[0.01]'
                        : 'border-transparent text-fg-dim hover:text-fg-muted'
                    }`}
                  >
                    <FileText className="h-3.5 w-3.5" />
                    <span className="truncate max-w-[120px]">{doc.title}</span>
                  </button>
                ))}
              </div>

              {/* Immersive Text Reader Workspace */}
              <div className="flex-1 overflow-y-auto custom-scrollbar p-6 space-y-6">
                {activeDoc ? (
                  <>
                    <div className="border-b border-border-muted/50 pb-4">
                      <span className="text-[10px] font-mono text-accent-primary uppercase tracking-wider">
                        Document Classification: {activeDoc.category}
                      </span>
                      <h2 className="text-lg font-display font-medium text-fg-base mt-1">
                        {activeDoc.title}
                      </h2>
                    </div>

                    <div className="text-xs text-fg-muted font-body leading-relaxed space-y-4 max-w-2xl">
                      <p>
                        This segment outlines the factual chronology. The plaintiff filed a motion for preliminary injunction citing statutory ambiguity. The argument focuses on whether the agency exceeded its executive mandate.
                      </p>
                      
                      <div className={`p-4 rounded-lg border transition-all duration-350 ${
                        selectedNode?.data.category === 'fact' 
                          ? 'border-fact/30 bg-fact/5 text-fg-base' 
                          : 'border-border-muted/40 bg-white/[0.01]'
                      }`}>
                        <div className="text-[9px] font-mono text-fg-dim uppercase tracking-wider flex items-center gap-1.5">
                          <Sparkles className="h-3 w-3 text-fact" />
                          Narrative Reconstruction Target
                        </div>
                        <p className="mt-2">
                          {activeDoc.contentSnippet}
                        </p>
                      </div>

                      <p>
                        A major consideration of the court remains the doctrine of statutory deference. When reviewing a statutory scheme where Congress has not directly spoken, the courts must determine if the interpretation fits within administrative boundaries.
                      </p>

                      <div className={`p-4 rounded-lg border transition-all duration-350 ${
                        selectedNode?.data.category === 'law' 
                          ? 'border-law/30 bg-law/5 text-fg-base' 
                          : 'border-border-muted/40 bg-white/[0.01]'
                      }`}>
                        <div className="text-[9px] font-mono text-fg-dim uppercase tracking-wider flex items-center gap-1.5">
                          <Sparkles className="h-3 w-3 text-law" />
                          Applicable Precedent / Statute
                        </div>
                        <p className="mt-2">
                          {selectedNode?.data.category === 'law' 
                            ? selectedNode.data.description 
                            : 'Chevron Step One requires verifying if Congress has directly spoken to the precise question at issue. If the intent of Congress is clear, that is the end of the matter; for the court, as well as the agency, must give effect to the unambiguously expressed intent of Congress.'
                          }
                        </p>
                        {selectedNode?.data.citation && (
                          <div className="mt-2 text-[9px] font-mono text-fg-dim">
                            CITATION: {selectedNode.data.citation}
                          </div>
                        )}
                      </div>

                      <p>
                        Consequently, the record establishes that the initial determinations of the administrative bodies complied with procedural guidelines. The case records were aggregated and processed under regulatory requirements.
                      </p>
                    </div>
                  </>
                ) : (
                  <div className="flex h-full flex-col items-center justify-center text-fg-dim text-xs">
                    No active document selected.
                  </div>
                )}
              </div>
            </motion.div>
          )}
        </AnimatePresence>

        {/* Panel collapse handles */}
        <button
          onClick={() => setLeftPanelExpanded(!leftPanelExpanded)}
          className="absolute left-[-2px] top-1/2 translate-y-[-50%] z-20 h-24 w-4 rounded-r border border-border-muted bg-bg-panel/90 flex items-center justify-center hover:bg-accent-primary/20 hover:text-accent-primary cursor-pointer transition-colors shadow-glow-amethyst"
          style={{ left: leftPanelExpanded ? '40vw' : '0' }}
          aria-label={leftPanelExpanded ? 'Collapse reader' : 'Expand reader'}
        >
          <div className="text-[9px] font-mono select-none">
            {leftPanelExpanded ? '◀' : '▶'}
          </div>
        </button>

        {/* RIGHT COLUMN: React Flow Visual Reasoning Canvas */}
        <div className="flex-1 h-full flex flex-col overflow-hidden relative">
          
          {/* Node Category Filters Toolbar */}
          <div className="absolute top-4 left-4 z-10 flex flex-wrap items-center gap-2 rounded-lg border border-border-muted bg-bg-panel/85 p-2 backdrop-blur shadow-glow-amethyst">
            <div className="flex items-center gap-1 text-[10px] font-mono text-fg-dim uppercase tracking-wider mr-2 border-r border-border-muted/50 pr-2">
              <Filter className="h-3 w-3" />
              <span>Filters</span>
            </div>
            
            <button
              onClick={() => toggleFilter('law')}
              className={`flex items-center gap-1.5 rounded px-2.5 py-1 text-[10px] font-mono font-medium border transition-colors ${
                filters.law 
                  ? 'bg-law/10 border-law/30 text-law' 
                  : 'bg-transparent border-border-muted text-fg-dim hover:text-fg-muted'
              }`}
            >
              <div className="h-1.5 w-1.5 rounded-full bg-law" />
              Laws
            </button>

            <button
              onClick={() => toggleFilter('fact')}
              className={`flex items-center gap-1.5 rounded px-2.5 py-1 text-[10px] font-mono font-medium border transition-colors ${
                filters.fact 
                  ? 'bg-fact/10 border-fact/30 text-fact' 
                  : 'bg-transparent border-border-muted text-fg-dim hover:text-fg-muted'
              }`}
            >
              <div className="h-1.5 w-1.5 rounded-full bg-fact" />
              Facts
            </button>

            <button
              onClick={() => toggleFilter('chronology')}
              className={`flex items-center gap-1.5 rounded px-2.5 py-1 text-[10px] font-mono font-medium border transition-colors ${
                filters.chronology 
                  ? 'bg-chronology/10 border-chronology/30 text-chronology' 
                  : 'bg-transparent border-border-muted text-fg-dim hover:text-fg-muted'
              }`}
            >
              <div className="h-1.5 w-1.5 rounded-full bg-chronology" />
              Chronology
            </button>
          </div>

          {/* Graph Core View */}
          <div className="flex-1">
            <ReasoningMap />
          </div>

          {/* FLOATING BOTTOM PANEL: Selected Node Details */}
          <AnimatePresence>
            {selectedNode && (
              <motion.div
                initial={{ y: 150, opacity: 0 }}
                animate={{ y: 0, opacity: 1 }}
                exit={{ y: 150, opacity: 0 }}
                transition={{ duration: 0.3, ease: 'easeOut' }}
                className="absolute bottom-4 left-4 right-4 z-10 max-h-48 overflow-y-auto custom-scrollbar contain-layout"
              >
                <Card className="p-4 md:p-5 flex flex-col md:flex-row justify-between items-start md:items-center gap-4 bg-bg-panel/95 backdrop-blur-lg">
                  <div className="flex flex-col gap-1.5 max-w-3xl">
                    <div className="flex items-center gap-2">
                      <span className={`text-[10px] font-mono tracking-widest uppercase rounded px-2 py-0.5 border ${
                        selectedNode.data.category === 'law' 
                          ? 'bg-law/10 border-law/20 text-law' 
                          : selectedNode.data.category === 'fact'
                          ? 'bg-fact/10 border-fact/20 text-fact'
                          : 'bg-chronology/10 border-chronology/20 text-chronology'
                      }`}>
                        {selectedNode.data.category}
                      </span>
                      {selectedNode.data.citation && (
                        <span className="text-[10px] font-mono text-fg-dim">
                          CITATION: {selectedNode.data.citation}
                        </span>
                      )}
                      {selectedNode.data.date && (
                        <span className="text-[10px] font-mono text-fg-dim">
                          DATE: {selectedNode.data.date}
                        </span>
                      )}
                    </div>
                    <h3 className="text-sm font-display font-semibold text-fg-base">
                      {selectedNode.data.label}
                    </h3>
                    <p className="text-xs text-fg-muted leading-relaxed">
                      {selectedNode.data.description}
                    </p>
                  </div>

                  <div className="flex gap-2.5 w-full md:w-auto border-t md:border-t-0 border-border-muted pt-3.5 md:pt-0">
                    <Button
                      variant="glass"
                      size="sm"
                      onClick={() => setSelectedNodeId(null)}
                      className="flex-1 md:flex-initial"
                    >
                      Dismiss Map Focus
                    </Button>
                  </div>
                </Card>
              </motion.div>
            )}
          </AnimatePresence>
        </div>
      </div>
    </div>
  );
};
export default WorkspaceLayout;
