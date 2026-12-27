"use client";

import type { Interface } from "@/lib/profiles";
import PhasedReading from "./reading/PhasedReading";
import ReadingResultV4 from "./reading/ReadingResultV4";
import type { ReadingResult, ReadingViewV4 } from "./reading/model";

export type ReadingView = ReadingViewV4;
export type Result = ReadingResult;
export const ReadingReport = ReadingResultV4;

export default function ReadingModule<T extends { reading: ReadingView | null }>(
  props: {
    reading: ReadingView;
    attempt: string;
    locale: Interface;
    standalone: boolean;
    readOnly?: boolean;
    onChange: (value: T) => Promise<void>;
  },
) {
  return <PhasedReading<T> {...props} />;
}
