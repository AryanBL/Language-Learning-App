const bands = ["A1", "A2", "B1", "B2", "C1", "C2"];

export default function BandScale({ level, label }: { level: string | null; label: string }) {
  return <ol className="band-chart cefr-scale" dir="ltr" aria-label={label}>
    {bands.map(band => <li key={band} aria-current={band === level ? "true" : undefined}>
      <span className="band-column" aria-hidden="true" /><span>{band}</span>
    </li>)}
  </ol>;
}
