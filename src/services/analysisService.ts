import type { LegalCase } from '@/stores/caseStore';

// Simulated API calls to AI narrative reconstruction models
export const analysisService = {
  analyzeDocumentPayload: async (fileList: File[]): Promise<{ summary: string; length: number }> => {
    // Simulate delay
    await new Promise((resolve) => setTimeout(resolve, 1500));
    return {
      summary: `Extracted facts from ${fileList.length} files. Narrative reconstruction completed.`,
      length: fileList.length
    };
  },
  
  fetchCaseMetadata: async (caseId: string): Promise<Partial<LegalCase>> => {
    await new Promise((resolve) => setTimeout(resolve, 500));
    return {
      id: caseId,
      status: 'ready'
    };
  }
};
export default analysisService;
