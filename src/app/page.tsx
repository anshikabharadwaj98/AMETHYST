'use client';

import React, { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useAuthStore } from '@/features/auth/authStore';
import { useCaseStore } from '@/stores/caseStore';
import { Button } from '@/components/ui/Button';
import { Card } from '@/components/ui/Card';
import { motion } from 'framer-motion';
import { Scale, BookOpen, ChevronRight, Gavel, FolderKanban, User, LogOut } from 'lucide-react';

export default function LandingPage() {
  const router = useRouter();
  const { user, signInWithGoogle, signOut, initializeAuth } = useAuthStore();
  const { cases, fetchCases, setActiveCaseId } = useCaseStore();

  useEffect(() => {
    const unsubscribe = initializeAuth();
    return () => unsubscribe();
  }, [initializeAuth]);

  useEffect(() => {
    fetchCases();
  }, [fetchCases]);

  const handleSelectCase = (id: string) => {
    setActiveCaseId(id);
    router.push(`/workspace/${id}`);
  };

  return (
    <div className="relative flex min-h-screen flex-col justify-between bg-bg-base text-fg-base overflow-y-auto custom-scrollbar p-6 md:p-12">
      {/* Background gradients */}
      <div className="absolute inset-0 -z-10 bg-[radial-gradient(ellipse_at_top_right,oklch(0.62_0.18_295_/_0.06),transparent_50%)]" />
      <div className="absolute inset-0 -z-10 bg-[radial-gradient(ellipse_at_bottom_left,oklch(0.65_0.15_330_/_0.04),transparent_50%)]" />

      {/* Header */}
      <header className="flex items-center justify-between">
        <div className="flex items-center gap-2">
          <Scale className="h-6 w-6 text-accent-primary" />
          <span className="font-display text-lg font-semibold tracking-wider text-fg-base">
            AMETHYST
          </span>
        </div>
        <div className="flex items-center gap-4 text-xs font-mono text-fg-dim">
          {user && (
            <div className="hidden sm:flex items-center gap-1.5 rounded-full border border-border-muted bg-white/[0.01] px-2.5 py-1 text-[10px] text-fg-dim">
              <User className="h-3 w-3 text-accent-primary" />
              <span>{user.email}</span>
            </div>
          )}
          <span>V1.0.0 // AI INVESTIGATIVE WORKSPACE</span>
        </div>
      </header>

      {/* Main Grid */}
      <main className="grid grid-cols-1 gap-12 lg:grid-cols-12 items-center my-12">
        {/* Left: Product Hero */}
        <div className="lg:col-span-7 flex flex-col gap-6">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, ease: 'easeOut' }}
            className="inline-flex items-center gap-2 rounded-full border border-accent-primary/20 bg-accent-primary/5 px-3 py-1 text-xs font-mono text-accent-primary w-fit"
          >
            <Gavel className="h-3.5 w-3.5" />
            Legal Narrative Reconstruction Engine
          </motion.div>

          <motion.h1
            initial={{ opacity: 0, y: 25 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.1, ease: 'easeOut' }}
            className="text-4xl font-extrabold tracking-tight md:text-5xl lg:text-6xl font-display leading-[1.1]"
          >
            Translate dense briefs into{' '}
            <span className="bg-gradient-to-r from-accent-primary to-accent-secondary bg-clip-text text-transparent">
              visual reasoning
            </span>{' '}
            maps.
          </motion.h1>

          <motion.p
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.2, ease: 'easeOut' }}
            className="text-base text-fg-muted max-w-xl leading-relaxed"
          >
            Amethyst parses volumes of legal filings, chronologies, and rulings,
            constructing clean, interactive dependency graphs that isolate facts,
            governing statutes, and logical arguments.
          </motion.p>
        </div>

        {/* Right: Auth / Entry Panels */}
        <motion.div
          initial={{ opacity: 0, scale: 0.97 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.5, delay: 0.3 }}
          className="lg:col-span-5 flex flex-col gap-6"
        >
          {/* OAuth Portal Card */}
          <Card className="p-6 md:p-8 flex flex-col gap-6">
            <div>
              <h2 className="text-xl font-display font-medium text-fg-base">
                {user ? 'Welcome to Amethyst' : 'Access Workspace'}
              </h2>
              <p className="text-xs text-fg-dim mt-1.5 leading-relaxed">
                {user
                  ? `Signed in as ${user.email}. Access the investigator library below.`
                  : 'Authenticate using Supabase Google OAuth to save custom case evaluations.'}
              </p>
            </div>

            {!user ? (
              <Button
                variant="glass"
                onClick={signInWithGoogle}
                className="w-full flex justify-center py-3 border border-white/10 hover:border-white/20 transition-all"
              >
                <svg className="mr-2 h-4 w-4" viewBox="0 0 24 24" fill="currentColor">
                  <path d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z" fill="#4285F4"/>
                  <path d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z" fill="#34A853"/>
                  <path d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.06H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.94l3.66-2.85z" fill="#FBBC05"/>
                  <path d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.06l3.66 2.85c.87-2.6 3.3-4.53 6.16-4.53z" fill="#EA4335"/>
                </svg>
                Continue with Google
              </Button>
            ) : (
              <div className="flex flex-col gap-3">
                <Button
                  variant="primary"
                  onClick={() => router.push('/processing')}
                  className="w-full"
                >
                  <FolderKanban className="h-4 w-4 mr-1.5" />
                  Analyze New Case
                </Button>
                <Button
                  variant="ghost"
                  onClick={signOut}
                  className="w-full text-fg-dim hover:text-accent-secondary"
                >
                  <LogOut className="h-3.5 w-3.5 mr-1.5" />
                  Sign Out
                </Button>
              </div>
            )}
          </Card>

          {/* Quick Sandbox Evaluation Card */}
          <Card className="p-6 md:p-8 flex flex-col gap-4">
            <div>
              <h3 className="text-sm font-display font-medium tracking-wider text-accent-secondary uppercase">
                Explore Case Maps
              </h3>
              <p className="text-xs text-fg-dim mt-1">
                Skip authentication to run diagnostic audits on active Supreme Court cases.
              </p>
            </div>

            <div className="flex flex-col gap-3.5 mt-2">
              {cases.map((legalCase) => (
                <div
                  key={legalCase.id}
                  onClick={() => handleSelectCase(legalCase.id)}
                  className="group flex items-center justify-between rounded-lg border border-border-muted bg-white/[0.02] p-3.5 hover:bg-white/[0.04] hover:border-accent-primary/20 cursor-pointer transition-all"
                >
                  <div className="flex items-center gap-3">
                    <div className="rounded-md bg-accent-primary/5 p-2 text-accent-primary group-hover:bg-accent-primary/10 transition-colors">
                      <BookOpen className="h-4 w-4" />
                    </div>
                    <div>
                      <h4 className="text-xs font-semibold text-fg-base">
                        {legalCase.title.split('v.')[0]} v. {legalCase.title.split('v.')[1]}
                      </h4>
                      <p className="text-[10px] text-fg-dim font-mono mt-0.5">
                        {legalCase.jurisdiction}
                      </p>
                    </div>
                  </div>
                  <ChevronRight className="h-4 w-4 text-fg-dim group-hover:text-fg-base group-hover:translate-x-1 transition-all" />
                </div>
              ))}
            </div>
          </Card>
        </motion.div>
      </main>

      {/* Footer */}
      <footer className="flex flex-col sm:flex-row items-center justify-between border-t border-border-muted pt-6 gap-4">
        <span className="text-xs text-fg-dim">
          © 2026 Amethyst Inc. All rights reserved.
        </span>
        <div className="flex gap-6 text-xs text-fg-dim">
          <a href="#" className="hover:text-fg-muted transition-colors">Documentation</a>
          <a href="#" className="hover:text-fg-muted transition-colors">Privacy Policy</a>
          <a href="#" className="hover:text-fg-muted transition-colors">Terms of Service</a>
        </div>
      </footer>
    </div>
  );
}
