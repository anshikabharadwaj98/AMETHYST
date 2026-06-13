'use client';

import React, { useState } from 'react';
import { useRouter } from 'next/navigation';
import { useCaseStore } from '@/stores/caseStore';
import { Button } from '@/components/ui/Button';
import { Card } from '@/components/ui/Card';
import { motion, AnimatePresence } from 'framer-motion';
import { FileUp, Sparkles, Binary, CheckCircle, Database } from 'lucide-react';

export default function ProcessingPage() {
  const router = useRouter();
  const { createCase, uploadProgress, loading } = useCaseStore();
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [selectedFiles, setSelectedFiles] = useState<File[]>([]);
  const [isDragOver, setIsDragOver] = useState(false);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files.length > 0) {
      setSelectedFiles(Array.from(e.target.files));
    }
  };

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragOver(true);
  };

  const handleDragLeave = () => {
    setIsDragOver(false);
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragOver(false);
    if (e.dataTransfer.files && e.dataTransfer.files.length > 0) {
      setSelectedFiles(Array.from(e.dataTransfer.files));
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!title || selectedFiles.length === 0) return;
    
    const caseId = await createCase(title, description, selectedFiles);
    router.push(`/workspace/${caseId}`);
  };

  const getStageText = () => {
    if (uploadProgress < 25) return 'Ingesting document payloads...';
    if (uploadProgress < 50) return 'Tokenizing document blocks & resolving lines...';
    if (uploadProgress < 75) return 'Constructing fact & statute narrative mappings...';
    if (uploadProgress < 90) return 'Validating reasoning graph relationships...';
    return 'Finalizing vector search indices & initializing canvas...';
  };

  const getStageIcon = () => {
    if (uploadProgress < 25) return <FileUp className="h-6 w-6 text-accent-primary animate-pulse" />;
    if (uploadProgress < 50) return <Binary className="h-6 w-6 text-accent-secondary animate-spin" />;
    if (uploadProgress < 90) return <Sparkles className="h-6 w-6 text-accent-primary animate-pulse" />;
    return <Database className="h-6 w-6 text-accent-secondary animate-bounce" />;
  };

  return (
    <div className="relative flex min-h-screen flex-col items-center justify-center bg-bg-base text-fg-base p-6 overflow-y-auto custom-scrollbar">
      {/* Background elements */}
      <div className="absolute inset-0 -z-10 bg-[radial-gradient(circle_at_center,oklch(0.62_0.18_295_/_0.05),transparent_60%)]" />

      <div className="w-full max-w-2xl">
        <AnimatePresence mode="wait">
          {!loading ? (
            <motion.div
              key="upload-form"
              initial={{ opacity: 0, y: 15 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -15 }}
              transition={{ duration: 0.3 }}
            >
              <Card className="p-6 md:p-8 flex flex-col gap-6">
                <div>
                  <h1 className="text-2xl font-display font-medium text-fg-base">
                    Analyze Legal Dossier
                  </h1>
                  <p className="text-xs text-fg-dim mt-1.5 leading-relaxed">
                    Upload case filings, briefs, or opinions to construct a narrative reasoning map.
                  </p>
                </div>

                <form onSubmit={handleSubmit} className="flex flex-col gap-5">
                  <div className="flex flex-col gap-2">
                    <label className="text-xs font-display font-semibold tracking-wider text-fg-muted uppercase">
                      Case Title
                    </label>
                    <input
                      type="text"
                      required
                      placeholder="e.g. Chevron U.S.A. v. NRDC"
                      value={title}
                      onChange={(e) => setTitle(e.target.value)}
                      className="rounded-lg border border-border-muted bg-white/[0.02] p-3 text-sm text-fg-base outline-none focus:border-accent-primary transition-all"
                    />
                  </div>

                  <div className="flex flex-col gap-2">
                    <label className="text-xs font-display font-semibold tracking-wider text-fg-muted uppercase">
                      Overview Description (Optional)
                    </label>
                    <textarea
                      placeholder="Brief legal summary of disputes..."
                      value={description}
                      onChange={(e) => setDescription(e.target.value)}
                      rows={2}
                      className="rounded-lg border border-border-muted bg-white/[0.02] p-3 text-sm text-fg-base outline-none focus:border-accent-primary transition-all resize-none"
                    />
                  </div>

                  {/* Drag-and-drop Dropzone */}
                  <div
                    onDragOver={handleDragOver}
                    onDragLeave={handleDragLeave}
                    onDrop={handleDrop}
                    className={`flex flex-col items-center justify-center rounded-xl border-2 border-dashed p-8 transition-all ${
                      isDragOver
                        ? 'border-accent-primary bg-accent-primary/5'
                        : 'border-border-muted bg-white/[0.01]'
                    }`}
                  >
                    <input
                      type="file"
                      multiple
                      id="case-files"
                      onChange={handleFileChange}
                      className="hidden"
                    />
                    <FileUp className={`h-10 w-10 mb-4 transition-colors ${isDragOver ? 'text-accent-primary' : 'text-fg-dim'}`} />
                    
                    <label
                      htmlFor="case-files"
                      className="text-sm font-display font-medium text-accent-primary hover:text-accent-primary/80 cursor-pointer transition-colors"
                    >
                      Browse legal files
                    </label>
                    <p className="text-[10px] text-fg-dim mt-1.5">
                      PDF, DOCX, or TXT up to 50MB
                    </p>

                    {selectedFiles.length > 0 && (
                      <div className="mt-6 flex flex-col gap-2 w-full max-w-sm">
                        <div className="text-[10px] font-mono text-fg-dim text-center uppercase tracking-wider">
                          Staged Files ({selectedFiles.length})
                        </div>
                        {selectedFiles.map((file, idx) => (
                          <div key={idx} className="flex items-center justify-between rounded bg-white/[0.02] border border-border-muted p-2 text-xs">
                            <span className="truncate text-fg-muted max-w-[200px]">
                              {file.name}
                            </span>
                            <span className="text-[10px] font-mono text-fg-dim">
                              {(file.size / 1024 / 1024).toFixed(2)} MB
                            </span>
                          </div>
                        ))}
                      </div>
                    )}
                  </div>

                  <div className="flex gap-4 border-t border-border-muted pt-5 mt-2">
                    <Button
                      type="button"
                      variant="outline"
                      onClick={() => router.push('/')}
                      className="flex-1"
                    >
                      Cancel
                    </Button>
                    <Button
                      type="submit"
                      variant="primary"
                      disabled={!title || selectedFiles.length === 0}
                      className="flex-1"
                    >
                      <Sparkles className="h-4 w-4" />
                      Deconstruct Case
                    </Button>
                  </div>
                </form>
              </Card>
            </motion.div>
          ) : (
            <motion.div
              key="loading-pipeline"
              initial={{ opacity: 0, scale: 0.98 }}
              animate={{ opacity: 1, scale: 1 }}
              exit={{ opacity: 0, scale: 1.02 }}
              transition={{ duration: 0.3 }}
            >
              <Card className="p-8 flex flex-col items-center text-center gap-8">
                <div className="rounded-full bg-white/[0.02] border border-border-muted p-6 shadow-glow-amethyst">
                  {getStageIcon()}
                </div>

                <div className="flex flex-col gap-2 w-full">
                  <h2 className="text-xl font-display font-medium text-fg-base">
                    Reasoning Pipeline Active
                  </h2>
                  <p className="text-xs text-fg-dim max-w-md mx-auto">
                    Our AI model is extracting key facts, citations, and timeline events from the dossiers.
                  </p>
                </div>

                {/* Progress Bar Container */}
                <div className="w-full max-w-md flex flex-col gap-2.5">
                  <div className="flex items-center justify-between text-xs font-mono text-fg-muted">
                    <span className="text-[10px] tracking-wider uppercase text-accent-primary">
                      {getStageText()}
                    </span>
                    <span className="font-semibold">{uploadProgress}%</span>
                  </div>
                  <div className="relative h-2 w-full rounded-full bg-border-muted overflow-hidden">
                    <motion.div
                      className="absolute top-0 bottom-0 left-0 bg-gradient-to-r from-accent-primary to-accent-secondary rounded-full"
                      initial={{ width: '0%' }}
                      animate={{ width: `${uploadProgress}%` }}
                      transition={{ duration: 0.2, ease: 'easeOut' }}
                    />
                  </div>
                </div>

                {/* Stage checklist */}
                <div className="flex flex-col gap-3 text-left w-full max-w-sm mt-2 border-t border-border-muted pt-6">
                  <div className="flex items-center gap-3 text-xs">
                    <CheckCircle className={`h-4 w-4 ${uploadProgress >= 10 ? 'text-accent-primary' : 'text-fg-dim'}`} />
                    <span className={uploadProgress >= 10 ? 'text-fg-base' : 'text-fg-dim'}>Document Payload Ingested</span>
                  </div>
                  <div className="flex items-center gap-3 text-xs">
                    <CheckCircle className={`h-4 w-4 ${uploadProgress >= 25 ? 'text-accent-primary' : 'text-fg-dim'}`} />
                    <span className={uploadProgress >= 25 ? 'text-fg-base' : 'text-fg-dim'}>Text Tokens & Citations Resolved</span>
                  </div>
                  <div className="flex items-center gap-3 text-xs">
                    <CheckCircle className={`h-4 w-4 ${uploadProgress >= 50 ? 'text-accent-primary' : 'text-fg-dim'}`} />
                    <span className={uploadProgress >= 50 ? 'text-fg-base' : 'text-fg-dim'}>Narrative Reasoning Constructed</span>
                  </div>
                  <div className="flex items-center gap-3 text-xs">
                    <CheckCircle className={`h-4 w-4 ${uploadProgress >= 75 ? 'text-accent-primary' : 'text-fg-dim'}`} />
                    <span className={uploadProgress >= 75 ? 'text-fg-base' : 'text-fg-dim'}>Relationship Graph Maps Generated</span>
                  </div>
                </div>
              </Card>
            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </div>
  );
}
