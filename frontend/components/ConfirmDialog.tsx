"use client";

import { useEffect, useId, useRef, type ReactNode } from "react";

export default function ConfirmDialog({ title, children, onCancel }: {
  title: string; children: ReactNode; onCancel: () => void;
}) {
  const ref = useRef<HTMLDialogElement>(null);
  const titleId = useId();
  useEffect(() => {
    const dialog = ref.current;
    const previous = document.activeElement;
    dialog?.showModal();
    return () => {
      dialog?.close();
      if (previous instanceof HTMLElement) previous.focus();
    };
  }, []);
  return <dialog ref={ref} aria-labelledby={titleId} onCancel={event => {
    event.preventDefault();
    onCancel();
  }}>
    <h3 id={titleId}>{title}</h3>
    {children}
  </dialog>;
}
