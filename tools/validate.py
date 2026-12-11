#!/usr/bin/env python3
"""Validate an architecture instance file against the DDD strategic ontology.

Usage: python3 tools/validate.py examples/example-architecture.ttl examples/order-context.ttl examples/shipping-context.ttl
Detects:
  1. disjointness violations (OWL reasoning would flag these as inconsistent)
  2. domain/range violations of the ontology's properties
  3. relationships not attached to any context map
  4. contexts in a map without a subdomain
"""
import sys
from rdflib import Graph, Namespace, RDF, RDFS, OWL

DDD = Namespace("https://ddd-ontology.example.org/ddd/strategic#")

g = Graph()
g.parse("ddd-strategic.ttl", format="turtle")
g.parse("ddd-tactical.ttl", format="turtle")
for f in sys.argv[1:]:
    g.parse(f, format="turtle")

errors = []

# subclass closure: class -> all its (transitive) superclasses
superclasses = {}
def supers(c):
    if c in superclasses:
        return superclasses[c]
    result = {c}
    for parent in g.objects(c, RDFS.subClassOf):
        result |= supers(parent)
    superclasses[c] = result
    return result

def types_of(x):
    """All classes x is an instance of, via rdf:type + subclass closure."""
    result = set()
    for t in g.objects(x, RDF.type):
        result |= supers(t)
    return result

# --- 1. disjointness violations -------------------------------------------
disjoint_groups = []
for s in g.subjects(RDF.type, OWL.AllDisjointClasses):
    members = list(g.objects(s, OWL.members))
    # expand rdf:List
    group = []
    node = members[0]
    while node and node != RDF.nil:
        first = list(g.objects(node, RDF.first))
        if first:
            group.append(first[0])
        node = list(g.objects(node, RDF.rest))[0]
    disjoint_groups.append(group)

for group in disjoint_groups:
    for i, a in enumerate(group):
        for b in group[i + 1:]:
            both = set(g.subjects(RDF.type, a)) & set(g.subjects(RDF.type, b))
            for x in both:
                errors.append(f"DISJOINTNESS: {x} is both {a.split('#')[-1]} and {b.split('#')[-1]}")

# --- 2. domain/range violations --------------------------------------------
for p in g.subjects(RDF.type, OWL.ObjectProperty):
    dom = list(g.objects(p, RDFS.domain))
    rng = list(g.objects(p, RDFS.range))
    for s, o in g.subject_objects(p):
        for d in dom:
            if d not in types_of(s):
                errors.append(f"DOMAIN: {s} --{p.split('#')[-1]}--> {o} but {s} is not a {d.split('#')[-1]}")
        for r in rng:
            if r not in types_of(o):
                errors.append(f"RANGE: {s} --{p.split('#')[-1]}--> {o} but {o} is not a {r.split('#')[-1]}")

# --- 3. orphan relationships ------------------------------------------------
attached = set(g.objects(None, DDD.hasRelationship))
for rel in set(g.subjects(RDF.type, None)):
    if DDD.ContextRelationship in types_of(rel) and rel not in attached:
        errors.append(f"ORPHAN: relationship {rel} is not attached to any ContextMap")

# --- 4. contexts without subdomain ------------------------------------------
for ctx in set(g.subjects(RDF.type, None)):
    if DDD.BoundedContext in types_of(ctx) and not list(g.objects(ctx, DDD.belongsToSubdomain)):
        errors.append(f"MISSING SUBDOMAIN: {ctx} has no ddd:belongsToSubdomain")

# --- 4b. functional property violations --------------------------------------
for p in g.subjects(RDF.type, OWL.FunctionalProperty):
    seen = {}
    for s, o in g.subject_objects(p):
        seen.setdefault(s, set()).add(o)
    for s, objs in seen.items():
        if len(objs) > 1:
            errors.append(
                f"FUNCTIONAL: {s} has {len(objs)} values for {p.split('#')[-1]}: {sorted(map(str, objs))}"
            )

# --- 5. asymmetric relationships without upstream/downstream ---------------
# (the opposite direction — upstream/downstream on symmetric types — is
#  already enforced by rdfs:domain in the ontology, see DOMAIN check above)
with open("queries/asymmetric-without-direction.rq") as f:
    MISSING_DIRECTION = f.read()
for row in g.query(MISSING_DIRECTION):
    errors.append(
        f"MISSING DIRECTION: asymmetric relationship {row.rel} uses {row.p.split('#')[-1]} "
        f"but has no ddd:upstream/ddd:downstream"
    )

if errors:
    print(f"{len(errors)} problem(s) found in {sys.argv[1:]}:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"{sys.argv[1:]}: OK, no problems found")
