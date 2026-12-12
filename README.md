# DDD Knowledge Graph Ontology

An RDF/OWL vocabulary for describing software architectures using the strategic and tactical patterns of Domain-Driven
Design (Evans, Vaughn).

## Modules

| File                | Namespace                                         | Content                                                                                               |
|---------------------|---------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| `ddd-strategic.ttl` | `https://ddd-ontology.example.org/ddd#` | Subdomains, bounded contexts, context maps, relationship types                                        |
| `ddd-tactical.ttl`  | `https://ddd-ontology.example.org/ddd#`  | Aggregates, entities, value objects, domain events, repositories, services, factories, specifications |

Both modules share the single namespace `https://ddd-ontology.example.org/ddd#` — instance files use just `ddd:`
for strategic and tactical terms alike.

- Language profile: **OWL 2 RL** (a subset of OWL 2 DL — everything here is also valid DL, so we can switch profiles
  later without redesign).
- Serialization: Turtle, version-controlled, human-readable.
- Term names follow the Context Mapper project and Evans' blue book.

## Usage

Describe your own architecture as instance data (see `examples/`), then query it with SPARQL or validate it with a
reasoner/SHACL, e.g.:

```bash
tools/validate examples/order/*.ttl
```

Checks your files against the OWL ontology as well as all `queries/check-*.rq` files.

## Design decisions

### Relationships: `upstream`/`downstream` as subproperties of `from`/`to`

We deliberately model them as **subproperties**, so queries/reasoners using only `from`/`to` see also `upstream`/
`downstream`, while still adding the semantic layer ("who depends on whom") on top, restricted to asymmetric
relationships.

The trade-off: the reverse rule — "asymmetric relationships must not use plain `from`/`to`" — needs negation and cannot
be expressed in OWL 2 RL, so it is checked by a SPARQL rule instead of the ontology.

## TODOs

- [ ] **Before publishing: replace the placeholder base IRI** `https://ddd-ontology.example.org/ddd/` with a persistent
  one: some organization's own domain or a w3id.org registration.
