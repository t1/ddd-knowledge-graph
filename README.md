# DDD Knowledge Graph Ontology

An RDF/OWL vocabulary for describing software architectures using the
strategic (and later tactical) patterns of Domain-Driven Design (Evans, Vaughn).

## Modules

| File | Namespace | Content |
|---|---|---|
| `ddd-strategic.ttl` | `https://ddd-ontology.example.org/ddd/strategic#` | Subdomains, bounded contexts, context maps, relationship types |
| `ddd-tactical.ttl`  | `https://ddd-ontology.example.org/ddd/tactical#`  | Aggregates, entities, value objects, domain events, repositories, services, factories, specifications; linked to strategic via `containedIn` |

- Language profile: **OWL 2 RL** (a subset of OWL 2 DL — everything here is also
  valid DL, so we can switch profiles later without redesign).
- Serialization: Turtle, version-controlled, human-readable.
- Term names follow the Context Mapper project and Evans' blue book.

## Usage

Describe your own architecture as instance data (see `examples/`), then query
it with SPARQL or validate it with a reasoner/SHACL, e.g. checking that no
context relationship is of two disjoint types at once.

## Design decisions

### Relationships: `upstream`/`downstream` as subproperties of `fromContext`/`toContext`

We deliberately model `upstream`/`downstream` as **subproperties** of
`fromContext`/`toContext`, not as separate, unrelated properties.

Consequences:

- Queries/reasoners using only `fromContext`/`toContext` see **all**
  relationships uniformly, regardless of whether direction was expressed.
- `upstream`/`downstream` add the semantic layer ("who depends on whom") on
  top, restricted to asymmetric relationship types via
  `rdfs:domain ddd:AsymmetricRelationship`.

The trade-off: the reverse rule — "asymmetric relationships must not use plain
`from`/`to`" — needs negation and cannot be expressed in OWL 2 RL, so it is
checked by a SPARQL query (`queries/asymmetric-without-direction.rq`) instead
of the ontology. We accept this over modelling `upstream`/`downstream` as
standalone properties, which would have made every generic traversal query
miss the directional relationships.

### Relationships are binary

`fromContext`/`toContext` are `owl:FunctionalProperty`: a relationship has
exactly one source and one target, matching DDD's two-context relationships.

## TODOs

- [ ] **Before publishing: replace the placeholder base IRI**
  `https://ddd-ontology.example.org/ddd/` with a persistent one — either the
  organization's own domain or a w3id.org registration.
