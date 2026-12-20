"use client";

import { ChevronDown, GripHorizontal, GripVertical, RotateCcw, SlidersHorizontal } from "lucide-react";
import {
  type CSSProperties,
  type PointerEvent as ReactPointerEvent,
  type ReactNode,
  useCallback,
  useEffect,
  useId,
  useRef,
  useState,
} from "react";
import type { Interface } from "@/lib/profiles";

type LayoutMode = "wide" | "narrow";
type Values = { ratio: number; height: number };
type Limits = { min: number; max: number };

const WIDE_MIN_REM = 48;
const DIVIDER_REM = 1.25;

function clamp(value: number, min: number, max: number) {
  return Math.min(max, Math.max(min, value));
}

function rootRem() {
  return Number.parseFloat(getComputedStyle(document.documentElement).fontSize) || 16;
}

function readSaved(storageKey: string): Partial<Values> | null {
  try {
    const value: unknown = JSON.parse(localStorage.getItem(storageKey) ?? "null");
    if (!value || typeof value !== "object" || Array.isArray(value)) return null;
    const row = value as Record<string, unknown>;
    return {
      ratio: typeof row.ratio === "number" && Number.isFinite(row.ratio) ? row.ratio : undefined,
      height: typeof row.height === "number" && Number.isFinite(row.height) ? row.height : undefined,
    };
  } catch {
    return null;
  }
}

function persist(storageKey: string, values: Values) {
  try {
    localStorage.setItem(storageKey, JSON.stringify(values));
  } catch {
    // Layout storage is optional; resizing still works for this visit.
  }
}

export type StudySplitLabels = {
  resize: string;
  adjust: string;
  reset: string;
  width: string;
  height: string;
};

export default function StudySplit({
  storageKey,
  locale,
  primary,
  secondary,
  primaryLabel,
  secondaryLabel,
  labels,
  className = "",
  panesDir,
  panesLang,
  defaultRatio = 0.56,
  defaultHeight = 22,
  minPrimaryRem = 20,
  minSecondaryRem = 20,
  minHeightRem = 11,
  maxHeightRem = 36,
}: {
  storageKey: string;
  locale: Interface;
  primary: ReactNode;
  secondary: ReactNode;
  primaryLabel: string;
  secondaryLabel: string;
  labels: StudySplitLabels;
  className?: string;
  panesDir?: "ltr" | "rtl";
  panesLang?: string;
  defaultRatio?: number;
  defaultHeight?: number;
  minPrimaryRem?: number;
  minSecondaryRem?: number;
  minHeightRem?: number;
  maxHeightRem?: number;
}) {
  const id = useId();
  const primaryId = `${id}-primary`;
  const secondaryId = `${id}-secondary`;
  const root = useRef<HTMLDivElement>(null);
  const panes = useRef<HTMLDivElement>(null);
  const values = useRef<Values>({ ratio: defaultRatio, height: defaultHeight });
  const drag = useRef<{
    pointerId: number;
    x: number;
    y: number;
    ratio: number;
    height: number;
    width: number;
    rem: number;
    direction: number;
    minHeight: number;
    maxHeight: number;
  } | null>(null);
  const lastWidth = useRef(0);
  const [mode, setMode] = useState<LayoutMode>("wide");
  const [display, setDisplay] = useState<Values>({ ratio: defaultRatio, height: defaultHeight });
  const [limits, setLimits] = useState<Limits>({ min: 0.3, max: 0.7 });
  const [dragging, setDragging] = useState(false);
  const wide = mode === "wide";
  const number = new Intl.NumberFormat(locale);

  const bounds = useCallback((wideLayout: boolean, width: number, rem: number) => {
    if (wideLayout) {
      const minimum = (minPrimaryRem * rem) / width;
      const maximum = Math.max(
        minimum,
        (width - DIVIDER_REM * rem - minSecondaryRem * rem) / width,
      );
      return { min: minimum, max: maximum };
    }
    const minimum = minHeightRem;
    const maximum = Math.max(
      minimum,
      Math.min(maxHeightRem, (window.innerHeight * 0.62) / rem),
    );
    return { min: minimum, max: maximum };
  }, [maxHeightRem, minHeightRem, minPrimaryRem, minSecondaryRem]);

  const measure = useCallback(() => {
    const element = root.current;
    if (!element) return;
    const width = element.clientWidth;
    if (!width) return;
    lastWidth.current = width;
    const rem = rootRem();
    const nextMode: LayoutMode = width >= WIDE_MIN_REM * rem ? "wide" : "narrow";
    const nextLimits = bounds(nextMode === "wide", width, rem);
    if (nextMode === "wide") {
      const nextRatio = clamp(values.current.ratio, nextLimits.min, nextLimits.max);
      values.current.ratio = nextRatio;
    } else {
      const nextHeight = clamp(values.current.height, nextLimits.min, nextLimits.max);
      values.current.height = nextHeight;
    }
    setMode(nextMode);
    setLimits(nextLimits);
    setDisplay({ ...values.current });
    element.style.setProperty("--study-ratio", String(values.current.ratio * 100));
    element.style.setProperty("--study-height", `${values.current.height}rem`);
  }, [bounds]);

  useEffect(() => {
    const saved = readSaved(storageKey);
    if (saved?.ratio !== undefined) values.current.ratio = saved.ratio;
    if (saved?.height !== undefined) values.current.height = saved.height;
    measure();
    const element = root.current;
    if (!element) return;
    const observer = new ResizeObserver(entries => {
      const width = entries[0]?.contentRect.width ?? 0;
      if (width && Math.abs(width - lastWidth.current) > 0.5) measure();
    });
    observer.observe(element);
    const onResize = () => measure();
    window.addEventListener("resize", onResize);
    return () => {
      observer.disconnect();
      window.removeEventListener("resize", onResize);
      document.body.style.cursor = "";
      document.documentElement.style.userSelect = "";
    };
  }, [measure, storageKey]);

  const formatted = (value: number, wideLayout: boolean) => {
    if (wideLayout) {
      return `${number.format(Math.round(value * 100))}${locale === "fa" ? "٪" : "%"}`;
    }
    return `${number.format(Math.round(value * 10) / 10)} rem`;
  };

  const commit = (next: Partial<Values>, save = true) => {
    values.current = { ...values.current, ...next };
    const element = root.current;
    element?.style.setProperty("--study-ratio", String(values.current.ratio * 100));
    element?.style.setProperty("--study-height", `${values.current.height}rem`);
    setDisplay({ ...values.current });
    if (save) persist(storageKey, values.current);
  };

  const reset = () => {
    values.current = { ratio: defaultRatio, height: defaultHeight };
    try {
      localStorage.removeItem(storageKey);
    } catch {
      // Optional storage.
    }
    measure();
  };

  const currentBounds = () => {
    const element = root.current;
    const width = element?.clientWidth ?? 0;
    if (!width) return limits;
    return bounds(wide, width, rootRem());
  };

  const step = (direction: number, large = false) => {
    const limitsNow = currentBounds();
    if (wide) {
      const directionSign = getComputedStyle(panes.current ?? root.current!).direction === "rtl" ? -1 : 1;
      const percent = large ? 0.05 : 0.02;
      commit({
        ratio: clamp(values.current.ratio + direction * directionSign * percent, limitsNow.min, limitsNow.max),
      });
    } else {
      const amount = large ? 2 : 0.5;
      commit({
        height: clamp(values.current.height + direction * amount, limitsNow.min, limitsNow.max),
      });
    }
  };

  function onPointerDown(event: ReactPointerEvent<HTMLDivElement>) {
    if (event.pointerType === "mouse" && event.button !== 0) return;
    const element = panes.current;
    const width = element?.clientWidth ?? 0;
    if (!element || !width) return;
    event.preventDefault();
    event.currentTarget.focus({ preventScroll: true });
    const rem = rootRem();
    const limitsNow = bounds(wide, width, rem);
    drag.current = {
      pointerId: event.pointerId,
      x: event.clientX,
      y: event.clientY,
      ratio: values.current.ratio,
      height: values.current.height,
      width,
      rem,
      direction: getComputedStyle(element).direction === "rtl" ? -1 : 1,
      minHeight: limitsNow.min,
      maxHeight: limitsNow.max,
    };
    event.currentTarget.setPointerCapture(event.pointerId);
    setDragging(true);
    document.body.style.cursor = wide ? "col-resize" : "row-resize";
    document.documentElement.style.userSelect = "none";
  }

  function onPointerMove(event: ReactPointerEvent<HTMLDivElement>) {
    const state = drag.current;
    const element = root.current;
    if (!state || state.pointerId !== event.pointerId || !element) return;
    if (wide) {
      const delta = ((event.clientX - state.x) * state.direction) / state.width;
      const limitsNow = bounds(true, state.width, state.rem);
      const ratio = clamp(state.ratio + delta, limitsNow.min, limitsNow.max);
      values.current.ratio = ratio;
      element.style.setProperty("--study-ratio", String(ratio * 100));
    } else {
      const height = clamp(
        state.height + (event.clientY - state.y) / state.rem,
        state.minHeight,
        state.maxHeight,
      );
      values.current.height = height;
      element.style.setProperty("--study-height", `${height}rem`);
    }
  }

  function endDrag(event: ReactPointerEvent<HTMLDivElement>) {
    const state = drag.current;
    if (!state || state.pointerId !== event.pointerId) return;
    drag.current = null;
    setDragging(false);
    document.body.style.cursor = "";
    document.documentElement.style.userSelect = "";
    try {
      event.currentTarget.releasePointerCapture(event.pointerId);
    } catch {
      // Capture may already have been released.
    }
    commit({}, true);
  }

  function onKeyDown(event: React.KeyboardEvent<HTMLDivElement>) {
    const large = event.shiftKey;
    if (event.key === (wide ? "ArrowRight" : "ArrowDown")) {
      event.preventDefault();
      step(1, large);
    } else if (event.key === (wide ? "ArrowLeft" : "ArrowUp")) {
      event.preventDefault();
      step(-1, large);
    } else if (event.key === "Home" || event.key === "End") {
      event.preventDefault();
      const limitsNow = currentBounds();
      const target = event.key === "Home" ? limitsNow.min : limitsNow.max;
      commit(wide ? { ratio: target } : { height: target });
    }
  }

  const rangeMin = wide ? limits.min * 100 : limits.min;
  const rangeMax = wide ? limits.max * 100 : limits.max;
  const rangeValue = wide ? display.ratio * 100 : display.height;
  const rangeText = formatted(wide ? display.ratio : display.height, wide);
  const style = {
    "--study-ratio": display.ratio * 100,
    "--study-height": `${display.height}rem`,
  } as CSSProperties;

  return <div
    ref={root}
    className={`study-split ${className}`.trim()}
    data-layout={mode}
    data-dragging={dragging ? "true" : undefined}
    style={style}
  >
    <details className="study-adjust">
      <summary>
        <SlidersHorizontal size={16} aria-hidden="true" />
        <span>{labels.adjust}</span>
        <ChevronDown size={15} className="study-adjust-chevron" aria-hidden="true" />
      </summary>
      <div className="study-adjust-panel">
        <label>
          <span>{wide ? labels.width : labels.height}</span>
          <input
            type="range"
            min={rangeMin}
            max={rangeMax}
            step={wide ? 1 : 0.5}
            value={rangeValue}
            dir={wide && panesDir ? panesDir : undefined}
            aria-valuetext={rangeText}
            onChange={event => {
              const raw = Number(event.currentTarget.value);
              commit(wide ? { ratio: raw / 100 } : { height: raw });
            }}
          />
        </label>
        <button type="button" className="secondary" onClick={reset}>
          <RotateCcw size={15} aria-hidden="true" />
          {labels.reset}
        </button>
      </div>
    </details>
    <div
      ref={panes}
      className="study-split-panes"
      dir={panesDir}
      lang={panesLang}
    >
      <div
        id={primaryId}
        className="study-pane study-pane-primary"
        role="group"
        aria-label={primaryLabel}
      >
        {primary}
      </div>
      <div
        className="study-divider"
        role="separator"
        tabIndex={0}
        aria-label={labels.resize}
        aria-orientation={wide ? "vertical" : "horizontal"}
        aria-valuemin={wide ? Math.round(rangeMin) : Math.round(rangeMin * 10) / 10}
        aria-valuemax={wide ? Math.round(rangeMax) : Math.round(rangeMax * 10) / 10}
        aria-valuenow={wide ? Math.round(display.ratio * 100) : Math.round(display.height * 10) / 10}
        aria-valuetext={`${wide ? labels.width : labels.height} ${formatted(wide ? display.ratio : display.height, wide)}`}
        aria-controls={`${primaryId} ${secondaryId}`}
        onPointerDown={onPointerDown}
        onPointerMove={onPointerMove}
        onPointerUp={endDrag}
        onPointerCancel={endDrag}
        onLostPointerCapture={event => {
          if (drag.current?.pointerId === event.pointerId) endDrag(event);
        }}
        onDoubleClick={reset}
        onKeyDown={onKeyDown}
      >
        <span className="study-divider-grip" aria-hidden="true">
          {wide
            ? <GripVertical size={16} />
            : <GripHorizontal size={16} />}
        </span>
      </div>
      <div
        id={secondaryId}
        className="study-pane study-pane-secondary"
        role="group"
        aria-label={secondaryLabel}
      >
        {secondary}
      </div>
    </div>
  </div>;
}
