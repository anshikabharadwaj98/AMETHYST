import React from 'react';

interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: 'primary' | 'secondary' | 'outline' | 'ghost' | 'glass';
  size?: 'sm' | 'md' | 'lg';
  children: React.ReactNode;
}

export const Button: React.FC<ButtonProps> = ({
  variant = 'primary',
  size = 'md',
  className = '',
  children,
  ...props
}) => {
  const baseStyle = 'inline-flex items-center justify-center rounded-lg font-display text-sm font-medium transition-all focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent-primary disabled:opacity-50 disabled:pointer-events-none';
  
  const variants = {
    primary: 'bg-accent-primary text-fg-base shadow-lg shadow-accent-primary/10 hover:bg-accent-primary/90 hover:shadow-accent-primary/20 active:scale-[0.98]',
    secondary: 'bg-border-muted text-fg-base hover:bg-border-muted/80 hover:text-fg-base active:scale-[0.98]',
    outline: 'border border-border-muted bg-transparent text-fg-base hover:bg-border-muted hover:text-fg-base active:scale-[0.98]',
    ghost: 'bg-transparent text-fg-muted hover:bg-border-muted hover:text-fg-base',
    glass: 'bg-glass border-glass text-fg-base hover:bg-white/10 shadow-glow-amethyst active:scale-[0.98]'
  };

  const sizes = {
    sm: 'px-3 py-1.5 text-xs gap-1.5',
    md: 'px-4 py-2 text-sm gap-2',
    lg: 'px-6 py-3 text-base gap-2.5'
  };

  return (
    <button
      className={`${baseStyle} ${variants[variant]} ${sizes[size]} ${className}`}
      {...props}
    >
      {children}
    </button>
  );
};
