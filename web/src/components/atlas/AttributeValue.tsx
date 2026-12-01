/**
 * One row of an entity page's Attributes section: the items `attributeRows`
 * made, with Wikidata references linked. A reference an atlas entity holds
 * (`attribute_entities`, from the detail endpoint) opens that entity like
 * the page's other entity links; any other shows its label with a small link
 * out to Wikidata. Long lists show their first few, then "+k more".
 */
import { ExternalLink } from 'lucide-react';
import { Fragment, useState } from 'react';
import { PageLink } from '@/components/atlas/link-mode';
import type { AttributeItem, AttributeRef, AttributeRow } from '@/lib/entity-format';
import type { EntityDetail } from '@/lib/schemas/entity';

export type AttributeEntities = NonNullable<EntityDetail['attribute_entities']>;

/** Items shown before "+k more" (a person can list 40 roles, a town 58
 *  population figures). */
const LIST_LIMIT = 8;

function RefLink({
  part,
  entities,
  openEntity,
}: {
  part: AttributeRef;
  entities: AttributeEntities;
  openEntity: (id: string) => void;
}) {
  const atlas = entities[part.qid];
  if (atlas) {
    return (
      <PageLink
        intent={{ kind: 'entity', id: atlas.id }}
        onOpen={() => openEntity(atlas.id)}
        className="inline text-left underline decoration-border underline-offset-4 hover:decoration-foreground"
        title={part.label && part.label !== atlas.name ? atlas.name : undefined}
      >
        {part.label || atlas.name}
      </PageLink>
    );
  }
  const label = part.label || part.qid;
  return (
    <span>
      {label}
      <a
        href={`https://www.wikidata.org/wiki/${part.qid}`}
        target="_blank"
        rel="noopener noreferrer"
        title="On Wikidata"
        aria-label={`${label} on Wikidata`}
        className="ml-0.5 inline-flex text-muted-foreground/70 hover:text-foreground"
      >
        <ExternalLink size={10} aria-hidden />
      </a>
    </span>
  );
}

function Item({
  item,
  entities,
  openEntity,
}: {
  item: AttributeItem;
  entities: AttributeEntities;
  openEntity: (id: string) => void;
}) {
  return (
    <>
      {item.map((part, i) =>
        typeof part === 'string' ? (
          <Fragment key={i}>{part}</Fragment>
        ) : (
          <RefLink key={i} part={part} entities={entities} openEntity={openEntity} />
        ),
      )}
    </>
  );
}

export function AttributeValue({
  row,
  entities,
  openEntity,
}: {
  row: AttributeRow;
  entities: AttributeEntities;
  /** From the page's `usePageNav()`: kept out of the per-row component. */
  openEntity: (id: string) => void;
}) {
  const [all, setAll] = useState(false);
  const shown = all ? row.items : row.items.slice(0, LIST_LIMIT);
  const more = row.items.length > LIST_LIMIT && (
    <button
      type="button"
      onClick={() => setAll((v) => !v)}
      className="text-[12px] text-muted-foreground underline-offset-4 hover:text-foreground hover:underline"
    >
      {all ? 'Show fewer' : `+${row.items.length - LIST_LIMIT} more`}
    </button>
  );

  if (row.layout === 'lines') {
    return (
      <>
        <ul className="space-y-1">
          {shown.map((item, i) => (
            <li key={i}>
              <Item item={item} entities={entities} openEntity={openEntity} />
            </li>
          ))}
        </ul>
        {more && <div className="mt-1">{more}</div>}
      </>
    );
  }
  return (
    <>
      {shown.map((item, i) => (
        <Fragment key={i}>
          {i > 0 && (row.join === 'or' ? <span className="text-muted-foreground"> or </span> : ', ')}
          <Item item={item} entities={entities} openEntity={openEntity} />
        </Fragment>
      ))}
      {more && <> {more}</>}
    </>
  );
}
