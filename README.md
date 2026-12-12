# DDD Knowledge Graph Ontology

An RDF/OWL vocabulary for describing software architectures using the strategic and tactical patterns of Domain-Driven
Design (Evans, Vaughn).

> **Note:** the namespace `https://w3id.org/ddd-knowledge-graph#` is registered via
> [w3id PR #7513](https://github.com/perma-id/w3id.org/pull/7513) and will not dereference until that PR is
> merged. Until then, the IRIs are placeholders-in-progress, not broken links. You can use it just fine, already.

## Modules

| File                                     | Content                                                                                               |
|------------------------------------------|-------------------------------------------------------------------------------------------------------|
| [`ddd-strategic.ttl`](ddd-strategic.ttl) | Subdomains, bounded contexts, context maps, relationship types                                        |
| [`ddd-tactical.ttl`](ddd-tactical.ttl)   | Aggregates, entities, value objects, domain events, repositories, services, factories, specifications |

Both modules share the single namespace `https://w3id.org/ddd-knowledge-graph#` — instance files use just `ddd:` for
strategic and tactical terms alike.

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

## References

- Evans, *Domain-Driven Design: Tackling Complexity in the Heart of Software*
  (2003) — <https://www.informit.com/store/domain-driven-design-tackling-complexity-in-the-heart-9780321125217>
- Vernon, *Implementing Domain-Driven Design*
  (2013) — <https://www.informit.com/store/implementing-domain-driven-design-9780321834577>
- Context Mapper project (term names follow it) — <https://contextmapper.org/>
- Eric Evans' site, incl. the free DDD Reference — <https://www.domainlanguage.com/>
- DDD Community — <https://www.dddcommunity.org/>
