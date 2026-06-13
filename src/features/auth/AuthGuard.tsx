import React, { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useAuthStore } from './authStore';

interface AuthGuardProps {
  children: React.ReactNode;
}

export const AuthGuard: React.FC<AuthGuardProps> = ({ children }) => {
  const router = useRouter();
  const { user, loading, initialized, initializeAuth } = useAuthStore();

  useEffect(() => {
    // If not initialized, set up listener
    const unsubscribe = initializeAuth();
    return () => unsubscribe();
  }, [initializeAuth]);

  useEffect(() => {
    // Once auth is checked, redirect to home if user is unauthenticated
    if (initialized && !loading && !user) {
      router.replace('/');
    }
  }, [user, loading, initialized, router]);

  if (loading || !initialized) {
    // Immersive, cinematic dark loading state
    return (
      <div className="flex h-screen w-screen flex-col items-center justify-center bg-bg-base text-fg-base">
        <div className="relative flex items-center justify-center">
          {/* Pulsing ring aura */}
          <div className="absolute h-24 w-24 rounded-full border border-accent-primary/20 animate-pulse-slow shadow-glow-amethyst" />
          {/* Inner spin */}
          <div className="h-12 w-12 rounded-full border-2 border-accent-primary/10 border-t-accent-primary animate-spin" />
        </div>
        <div className="mt-8 text-sm font-display tracking-widest text-fg-muted uppercase animate-pulse">
          Decrypting Session...
        </div>
      </div>
    );
  }

  // If user is authenticated, render workspace children
  return user ? <>{children}</> : null;
};
