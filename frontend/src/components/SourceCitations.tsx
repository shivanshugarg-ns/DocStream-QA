import { SourceCitation } from "../api/types";

interface Props {
  citations: SourceCitation[];
}

export default function SourceCitations({ citations }: Props) {
  if (!citations || citations.length === 0) return null;
  return (
    <div className="citations">
      <ul className="cite-grid">
        {citations.map((c, idx) => (
          <li key={idx} className="cite-chip">
            <div className="cite-title">
              {c.source} {c.page ? `(p. ${c.page})` : ""}
            </div>
            {c.snippet && <div className="cite-snippet">{c.snippet}</div>}
          </li>
        ))}
      </ul>
    </div>
  );
}
