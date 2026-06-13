'use client';

import React, { useEffect } from 'react';
import { useParams } from 'next/navigation';
import { useCaseStore } from '@/stores/caseStore';
import dynamic from 'next/dynamic';

// Dynamically load the WorkspaceLayout to disable SSR.
// This prevents React Flow Canvas window/document reference errors during Next.js builds.
const WorkspaceLayout = dynamic(
  () => import('@/features/workspace/WorkspaceLayout').then((mod) => mod.WorkspaceLayout),
  { ssr: false }
);

export default function WorkspacePage() {
  const params = useParams();
  const { setActiveCaseId } = useCaseStore();
  const caseId = params.caseId as string;

  useEffect(() => {
    if (caseId) {
      setActiveCaseId(caseId);
    }
  }, [caseId, setActiveCaseId]);

  return <WorkspaceLayout />;
}
