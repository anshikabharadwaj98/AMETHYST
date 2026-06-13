import React, { useMemo } from 'react';
import { 
  ReactFlow, 
  Background, 
  Controls, 
  MiniMap, 
  BackgroundVariant,
  type NodeMouseHandler
} from '@xyflow/react';
import '@xyflow/react/dist/style.css';
import { useGraphStore } from '@/stores/graphStore';
import { LegalNode } from './LegalNode';

const NODE_TYPES = {
  legalNode: LegalNode
};

export const ReasoningMap: React.FC = () => {
  const { 
    nodes, 
    edges, 
    filters,
    onNodesChange, 
    onEdgesChange, 
    setSelectedNodeId 
  } = useGraphStore();

  const filteredNodes = useMemo(() => {
    return nodes.filter(node => {
      const category = node.data?.category;
      if (!category) return true;
      return filters[category as 'fact' | 'law' | 'entity' | 'chronology'];
    });
  }, [nodes, filters]);

  const filteredEdges = useMemo(() => {
    return edges.filter(edge => {
      const isSourceVisible = filteredNodes.some(n => n.id === edge.source);
      const isTargetVisible = filteredNodes.some(n => n.id === edge.target);
      return isSourceVisible && isTargetVisible;
    });
  }, [edges, filteredNodes]);

  const handleNodeClick: NodeMouseHandler = (_, node) => {
    setSelectedNodeId(node.id);
  };

  const handlePaneClick = () => {
    setSelectedNodeId(null);
  };

  return (
    <div className="relative w-full h-full bg-bg-base text-fg-base">
      <ReactFlow
        nodes={filteredNodes}
        edges={filteredEdges}
        onNodesChange={onNodesChange}
        onEdgesChange={onEdgesChange}
        nodeTypes={NODE_TYPES}
        onNodeClick={handleNodeClick}
        onPaneClick={handlePaneClick}
        fitView
        className="custom-reactflow-theme"
        minZoom={0.2}
        maxZoom={2}
      >
        <Background 
          variant={BackgroundVariant.Dots} 
          gap={16} 
          size={1} 
          color="rgba(255, 255, 255, 0.05)" 
        />
        <Controls 
          className="!bg-bg-panel !border-border-muted !rounded-lg !shadow-glow-amethyst" 
        />
        <MiniMap 
          className="!bg-bg-panel !border-border-muted !rounded-xl !shadow-glow-amethyst"
          nodeColor={(node) => {
            const cat = node.data?.category;
            if (cat === 'law') return 'oklch(0.72 0.14 140 / 0.8)';
            if (cat === 'fact') return 'oklch(0.68 0.12 210 / 0.8)';
            if (cat === 'entity') return 'oklch(0.75 0.12 50 / 0.8)';
            if (cat === 'chronology') return 'oklch(0.68 0.14 20 / 0.8)';
            return 'rgba(255, 255, 255, 0.2)';
          }}
          maskColor="rgba(9, 9, 11, 0.75)"
        />
      </ReactFlow>
    </div>
  );
};
