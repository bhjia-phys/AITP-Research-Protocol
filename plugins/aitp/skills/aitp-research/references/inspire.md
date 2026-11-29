# Follow a high-energy physics claim through INSPIRE

Start with the claim that matters to the calculation. Use public names, terms
and identifiers to find the closest source in INSPIRE. If an available copy
already contains the decisive passage, start there.

## Find the source and follow its use

The public literature service accepts HTTP GET requests. A browser or an
existing HTTP client suffices. Use a URL encoder for the query value. For
example, this request searches for a published record using its arXiv number:

```sh
curl -G 'https://inspirehep.net/api/literature' --data-urlencode 'q=arxiv:1302.0137' --data-urlencode 'fields=titles,arxiv_eprints,dois' --data-urlencode 'size=3'
```

1. Inspect `hits.hits` in the returned JSON. Match the title and identifier,
   and take the matching object's `id`. If the paper is unknown, try a title
   word with `t:` and add author or subject terms as needed. An ambiguous hit
   requires checking the record.
2. GET `https://inspirehep.net/api/literature/{recid}` with the numeric
   INSPIRE record ID. If resolving an arXiv identifier directly through
   `https://inspirehep.net/api/arxiv/{arxiv-id}`, take the numeric
   `metadata.control_number`, not the top-level `id` (which can be the
   arXiv identifier). For example, `1503.01409` maps to `1347290`.
3. For earlier work, inspect `metadata.references` and the paper's bibliography.
   Follow linked records; for unlinked entries use the DOI, arXiv ID or title.
   For later uses, query the literature endpoint with `refersto:recid:{recid}`
   using the numeric INSPIRE ID, or follow `links.citations` if the literature
   record supplies it. Start with a small page, choose `sort=mostrecent` if
   currency matters, and follow the response's `links.next` when useful. A
   higher citation count alone gives no evidence for a particular extension.

Follow through to the primary text. Record the edition read, the section,
equation or page, the assumptions in force and the step in the present
argument that the source supports. When a later paper changes the observable
or approximation, identify that change beside its citation.

## A failed lookup

Distinguish a parsed response with zero matches, a relevant record without a
linked reference, and a transport failure or HTML page in place of JSON.
If the direct arXiv route returns 404, try the literature query with the
unversioned arXiv ID, journal DOI or a distinctive title fragment and compare
the returned identifiers. A verified match in another source still serves the
research even if INSPIRE has no matching record.
If a shell or search index cannot retrieve JSON, open the encoded public GET
URL in an available browser. Inspect the response for the paper's identifier
or the search result envelope. If this also fails, try the public literature
page, a DOI or arXiv full text, or search a public author/title and follow
the bibliography manually. When
reporting the search boundary, say which route actually returned records,
which citation links were inspected and what coverage remains open.
Quantum-information and other adjacent literatures can require an index
covering those fields.

[INSPIRE REST API documentation](https://github.com/inspirehep/rest-api-doc) ·
[INSPIRE search terms and citation direction](https://help.inspirehep.net/knowledge-base/full-listing-of-search-terms/)
