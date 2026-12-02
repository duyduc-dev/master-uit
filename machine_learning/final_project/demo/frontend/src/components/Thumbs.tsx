import type { Attribute, Colors, GalleryItem } from '../types.ts'
import { viGroup } from '../util.ts'

interface Props {
  items: GalleryItem[]
  attribute: Attribute
  colors: Colors
}

/** Grid of the top-k retrieved faces, border coloured by group. */
export default function Thumbs({ items, attribute, colors }: Props) {
  return (
    <div className="thumbs">
      {items.map((it, i) => (
        <figure
          key={it.id}
          style={{ borderColor: colors[it[attribute]] }}
          title={`#${i + 1} · ${viGroup(it[attribute])} · cos=${it.score.toFixed(3)}`}
        >
          <img src={`/gallery/${it.file}`} alt={`hạng ${i + 1}`} loading="lazy" />
          <figcaption style={{ background: colors[it[attribute]] }}>{i + 1}</figcaption>
        </figure>
      ))}
    </div>
  )
}
