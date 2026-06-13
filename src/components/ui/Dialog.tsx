import React, { useRef, useEffect } from 'react';

interface DialogProps {
  isOpen: boolean;
  onClose: () => void;
  title: string;
  children: React.ReactNode;
}

export const Dialog: React.FC<DialogProps> = ({ isOpen, onClose, title, children }) => {
  const dialogRef = useRef<HTMLDialogElement>(null);

  useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog) return;

    if (isOpen) {
      if (!dialog.open) {
        dialog.showModal();
      }
    } else {
      if (dialog.open) {
        dialog.close();
      }
    }
  }, [isOpen]);

  useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog) return;

    const handleClose = () => {
      onClose();
    };
    dialog.addEventListener('close', handleClose);
    return () => dialog.removeEventListener('close', handleClose);
  }, [onClose]);

  // Fallback backdrop click dismissal for browsers that don't support closedby
  useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog) return;

    const handleBackdropClick = (event: MouseEvent) => {
      if (event.target !== dialog) return;

      const rect = dialog.getBoundingClientRect();
      const isInside = (
        rect.top <= event.clientY &&
        event.clientY <= rect.top + rect.height &&
        rect.left <= event.clientX &&
        event.clientX <= rect.left + rect.width
      );

      if (!isInside) {
        dialog.close();
      }
    };

    dialog.addEventListener('click', handleBackdropClick);
    return () => dialog.removeEventListener('click', handleBackdropClick);
  }, []);

  return (
    <dialog
      ref={dialogRef}
      className="dialog-animated w-full max-w-lg rounded-xl border border-border-muted bg-bg-panel p-6 shadow-glow-amethyst outline-none text-fg-base"
      aria-labelledby="dialog-title"
    >
      <div className="flex flex-col gap-4">
        <div className="flex items-center justify-between border-b border-border-muted pb-3">
          <h3 id="dialog-title" className="text-lg font-display font-medium">
            {title}
          </h3>
          <button
            onClick={onClose}
            className="rounded-lg p-1 text-fg-dim hover:bg-border-muted hover:text-fg-base transition-colors text-lg line-height-none"
            aria-label="Close dialog"
          >
            &times;
          </button>
        </div>
        <div className="text-sm text-fg-muted">{children}</div>
      </div>
    </dialog>
  );
};
