import React from 'react';
import { Handle, Position, type NodeProps } from '@xyflow/react';
import type { LegalNodeData } from '@/stores/graphStore';
import { Scale, BookOpen, AlertCircle, Calendar } from 'lucide-react';

export const LegalNode: React.FC<NodeProps> = ({ data, selected }) => {
  const { label, description, category, citation, date, importance } = data as unknown as LegalNodeData;

  // Visual variants depending on node category
  const theme = {
    law: {
      border: 'border-law/40',
      bg: 'bg-law/5',
      glow: 'shadow-law/5',
      text: 'text-law',
      icon: <BookOpen className="h-3.5 w-3.5" />
    },
    fact: {
      border: 'border-fact/40',
      bg: 'bg-fact/5',
      glow: 'shadow-fact/5',
      text: 'text-fact',
      icon: <AlertCircle className="h-3.5 w-3.5" />
    },
    entity: {
      border: 'border-entity/40',
      bg: 'bg-entity/5',
      glow: 'shadow-entity/5',
      text: 'text-entity',
      icon: <Scale className="h-3.5 w-3.5" />
    },
    chronology: {
      border: 'border-chronology/40',
      bg: 'bg-chronology/5',
      glow: 'shadow-chronology/5',
      text: 'text-chronology',
      icon: <Calendar className="h-3.5 w-3.5" />
    }
  }[category] || {
    border: 'border-white/20',
    bg: 'bg-white/5',
    glow: 'shadow-white/5',
    text: 'text-fg-base',
    icon: <AlertCircle className="h-3.5 w-3.5" />
  };

  const selectedRing = selected 
    ? 'ring-2 ring-accent-primary ring-offset-2 ring-offset-bg-base border-accent-primary shadow-[0_0_20px_oklch(0.62_0.18_295_/_0.2)]'
    : '';

  return (
    <div className={`w-80 rounded-xl border bg-glass/95 p-4 transition-all duration-300 ${theme.border} ${theme.bg} ${theme.glow} ${selectedRing}`}>
      {/* Target handle on top */}
      <Handle
        type="target"
        position={Position.Top}
        className="!bg-border-muted !border-none !w-2.5 !h-2.5 hover:!bg-accent-primary transition-colors"
      />

      <div className="flex flex-col gap-2">
        {/* Node Header */}
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-1.5 text-[10px] font-mono tracking-wider uppercase">
            <span className={theme.text}>{theme.icon}</span>
            <span className={theme.text}>{category}</span>
          </div>
          
          <div className={`rounded-full px-2 py-0.5 text-[9px] font-mono border ${
            importance === 'critical' 
              ? 'bg-accent-secondary/10 border-accent-secondary/20 text-accent-secondary' 
              : 'bg-white/5 border-white/10 text-fg-dim'
          }`}>
            {importance}
          </div>
        </div>

        {/* Node Label / Title */}
        <h3 className="text-xs font-semibold leading-normal font-display text-fg-base">
          {label}
        </h3>

        {/* Node Description (Clamped for preview) */}
        <p className="text-[10px] text-fg-muted leading-relaxed line-clamp-3">
          {description}
        </p>

        {/* Node Footer: Citation or Date */}
        {(citation || date) && (
          <div className="flex items-center justify-between border-t border-border-muted/40 pt-2 mt-1 text-[9px] font-mono text-fg-dim">
            {citation && <span className="truncate max-w-[150px]">CITE: {citation}</span>}
            {date && <span>DATE: {date}</span>}
          </div>
        )}
      </div>

      {/* Source handle on bottom */}
      <Handle
        type="source"
        position={Position.Bottom}
        className="!bg-border-muted !border-none !w-2.5 !h-2.5 hover:!bg-accent-primary transition-colors"
      />
    </div>
  );
};
