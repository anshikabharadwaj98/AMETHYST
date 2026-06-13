import React from 'react';

interface AppLayoutProps {
  children: React.ReactNode;
}

export const AppLayout: React.FC<AppLayoutProps> = ({ children }) => {
  return (
    <div className="min-h-screen bg-bg-base text-fg-base flex flex-col relative overflow-hidden">
      {children}
    </div>
  );
};
export default AppLayout;
