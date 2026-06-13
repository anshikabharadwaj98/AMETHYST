import React from 'react';

interface CardProps extends React.HTMLAttributes<HTMLDivElement> {
  variant?: 'glass' | 'panel' | 'outline';
  hoverable?: boolean;
  children: React.ReactNode;
}

export const Card: React.FC<CardProps> = ({
  variant = 'glass',
  hoverable = false,
  className = '',
  children,
  ...props
}) => {
  const baseStyle = 'rounded-xl transition-all duration-350';
  
  const variants = {
    glass: 'bg-glass border-glass shadow-glow-amethyst',
    panel: 'bg-bg-panel border border-border-muted',
    outline: 'border border-border-muted bg-transparent'
  };

  const hoverStyle = hoverable 
    ? 'hover:border-accent-primary/30 hover:shadow-accent-primary/5 hover:translate-y-[-2px]' 
    : '';

  return (
    <div
      className={`${baseStyle} ${variants[variant]} ${hoverStyle} ${className}`}
      {...props}
    >
      {children}
    </div>
  );
};
