# DDD Knowledge Graph Ontology

An RDF/OWL vocabulary for describing software architectures using the strategic and tactical patterns of Domain-Driven
Design (Evans, Vaughn).

The namespace `https://w3id.org/ddd-knowledge-graph#` is officially registered at
<https://w3id.org/ddd-knowledge-graph/>, which content-negotiates on the `Accept` header: browsers get this HTML page,
while RDF clients (`text/turtle`, `application/rdf+xml`, `*/*`, …) are answered with a `303 See Other` to the Turtle
distribution document [`ddd.ttl`](ddd.ttl) — so an RDF loader such as the knowledge-graph MCP server can load the
whole vocabulary from the single namespace URL.

<!-- Machine-readable alternates of the w3id.org identifier (discoverable Turtle serializations) -->
<link rel="alternate" type="text/turtle" href="https://w3id.org/ddd-knowledge-graph/ddd.ttl" title="DDD Knowledge Graph Ontology — full distribution document (owl:imports the strategic and tactical modules)" />
<link rel="alternate" type="text/turtle" href="https://w3id.org/ddd-knowledge-graph/ddd-strategic.ttl" title="Strategic module — subdomains, bounded contexts, context maps, relationship types" />
<link rel="alternate" type="text/turtle" href="https://w3id.org/ddd-knowledge-graph/ddd-tactical.ttl" title="Tactical module — aggregates, entities, value objects, domain events, repositories, services, factories, specifications" />

For an example demoing the usage of all terms (except for `ddd:SharedKernel` and `ddd:Conformist`), see [examples/shop](examples/shop/).

## Modules

| File                                     | Content                                                                                               |
|------------------------------------------|-------------------------------------------------------------------------------------------------------|
| [`ddd.ttl`](ddd.ttl)                     | Distribution document: `owl:imports` both modules — load this single file to get the whole vocabulary   |
| [`ddd-strategic.ttl`](ddd-strategic.ttl) | Subdomains, bounded contexts, context maps, relationship types                                        |
| [`ddd-tactical.ttl`](ddd-tactical.ttl)   | Aggregates, entities, value objects, domain events, repositories, services, factories, specifications |

Both modules share the single namespace `https://w3id.org/ddd-knowledge-graph#` — instance files use just `ddd:` for
strategic and tactical terms alike.

Note: there is no single `ddd:Subdomain` class. Subdomains are typed as `ddd:CoreDomain`, `ddd:GenericSubdomain`, or
`ddd:SupportingSubdomain` — SPARQL queries must match one of these (or rely on `rdfs:subClassOf` reasoning).

- Language profile: **OWL 2 RL** (a subset of OWL 2 DL — everything here is also valid DL, so we can switch profiles
  later without redesign).
- Serialization: Turtle, version-controlled, human-readable.
- Term names follow the Context Mapper project and Evans' blue book.

## Usage

Describe your own architecture as instance data (see [examples/](examples/)), then query it with SPARQL or validate it with a
reasoner/SHACL, e.g.:

```bash
tools/validate examples/shop/*.ttl
```

Checks your files against the OWL ontology as well as all `queries/check-*.rq` files.

To explore the files interactively with SPARQL, use the
[knowledge-graph-mcp](https://github.com/t1/knowledge-graph-mcp) MCP server: load the ontology modules plus your
instance files as a dataset and query them directly.

## Design decisions

### Relationships: `upstream`/`downstream` as subproperties of `from`/`to`

We deliberately model them as **subproperties**, so queries/reasoners using only `from`/`to` see also `upstream`/
`downstream`, while still adding the semantic layer ("who depends on whom") on top, restricted to asymmetric
relationships.

The trade-off: the reverse rule — "asymmetric relationships must not use plain `from`/`to`" — needs negation and cannot
be expressed in OWL 2 RL, so it is checked by a SPARQL rule instead of the ontology.

### Instance data conventions

Good defaults when writing Turtle instance data against this ontology (deviate when there is a reason):

- **One block per entity** — all edges of an entity in a single Turtle block, in the file where it primarily belongs.
  Per-context namespaces and files under `examples/shop/`: `<context>.ttl` for the bounded context and its tactical
  model, `<context>-glossary.ttl` for its ubiquitous language, `architecture.ttl` for the shared context map.
- **Naming** — short camelCase local names; the namespace already scopes them, e.g. `:aggregate`, `:term`,
  `:statusEnum` inside `.../shop-example/order/`. Where no context namespace scopes the name, use
  `<concept><Type>` (e.g. `:iamDomain`) — and for context relationships `<upstream-or-from><downstream-or-to><Type>`
  (e.g. `:iamOrderAnticorruptionLayer`, `:orderShippingPartnership`).
- **Linguistic vs. model layer** — the glossary holds only `ddd:UbiquitousLanguageTerm`s, each pointing to its context
  via `ddd:definedIn`. Model elements are not terms; they reference their term via `ddd:realizesTerm`. Enum members are
  `ddd:EnumValue`s pointing to their enum via `ddd:partOfEnum` — never glossary terms.
- **Edge direction** — membership edges point member→owner (`ddd:inMap`, `ddd:definedIn`, `ddd:partOfEnum`,
  `ddd:partOfAggregate`, `ddd:containedIn`, `ddd:belongsTo`, `ddd:persistedBy`); structural/functional edges point
  owner→member (`ddd:hasAggregateRoot`, `ddd:from`/`ddd:to`/`ddd:upstream`/`ddd:downstream`, `ddd:raises`,
  `ddd:appliesTo`, `ddd:composedOf`).
- **Prefixes** — empty prefix `:` first (things defined in the file), then `ddd:` for ontology terms.

### Messaging semantics: events vs. commands

- **Events are facts** (past tense, something that happened) — fire-and-forget is fine; consumers react but no one is obligated.
- **Commands are intents** — the receiver is expected to handle them. Sync commands are blocking API calls; async commands must be **queued** (guaranteed processing, retries) — never fire-and-forget.
- `ddd:synchronous` on a relationship marks the channel (sync API vs. async messaging); `ddd:DomainEvent` is always a fact, never a command.

## References

- Evans, *Domain-Driven Design: Tackling Complexity in the Heart of Software*
  (2003) — <https://www.informit.com/store/domain-driven-design-tackling-complexity-in-the-heart-9780321125217>
- Vernon, *Implementing Domain-Driven Design*
  (2013) — <https://www.informit.com/store/implementing-domain-driven-design-9780321834577>
- Context Mapper project (term names follow it) — <https://contextmapper.org/>
- Eric Evans' site, incl. the free DDD Reference — <https://www.domainlanguage.com/>
- DDD Community — <https://www.dddcommunity.org/>
