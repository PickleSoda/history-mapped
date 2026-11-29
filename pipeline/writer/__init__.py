"""Batch writer for entity texts: summary, significance and long description.

`python -m pipeline.writer batch` takes the next entities from the triage's
`write` queue (output/triage/<date>/entities.tsv.gz), finds each one's English
Wikipedia article by its Q-id (never by name: namesakes), and writes a brief
with the article text, the atlas's own facts and the current text. An
entity-writer agent turns the brief into texts.jsonl; `check` validates it;
`php artisan entity-texts:load` loads it.
"""
