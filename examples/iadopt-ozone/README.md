# I-ADOPT ozone example: VCP127 to VDP127

A declarative crosswalk between two I-ADOPT descriptions of the same variable, total column ozone.

- Variable A, [OzoneCV.ttl](https://github.com/mabablue/I-ADOPT-examples-playground/blob/main/ECV/Atmosphere/OzoneCV.ttl), uses community pattern [VCP127](https://github.com/mabablue/I-ADOPT-patterns-playground/blob/ebf5cc6ebbab80fb432ea5701bd86cd614be1f7a/pattern/domain_patterns/VCP127.md): a single object of interest ([ODP33](https://github.com/mabablue/I-ADOPT-patterns-playground/blob/ebf5cc6ebbab80fb432ea5701bd86cd614be1f7a/pattern/ODP33.md)) with the property "column molecular content".
- Variable B, [Ozone.ttl](https://github.com/mabablue/I-ADOPT-examples-playground/blob/main/ECV/Atmosphere/Ozone.ttl), uses design pattern VDP127: a ratio object of interest (ODP35), ozone over area, with the property "areal number density" and a constraint on the area.

Mapping rule [MR2](https://github.com/mabablue/I-ADOPT-patterns-playground/blob/ebf5cc6ebbab80fb432ea5701bd86cd614be1f7a/mapping/MR2.md) (ODP35 exactMatch ODP33) relates the two patterns. The LinkML-Map specification implements it, and running it on A yields B.

| File | What it is |
|---|---|
| `iadopt-vcp127.schema.yaml` | LinkML schema for Variable A (single object of interest, ODP33) |
| `iadopt-vdp127.schema.yaml` | LinkML schema for Variable B (ratio object of interest, ODP35) |
| `variable-a.yaml`, `variable-b.yaml` | The two Turtle variables as instance data |
| `vcp127-to-vdp127.transformation.yaml` | LinkML-Map specification, implements MR2 |
| `ozone-variables.sssom.tsv` | SSSOM, instance level: variable A to B, property to property |
| `iadopt-patterns.sssom.tsv` | SSSOM, pattern level: VDP127/VCP127, ODP35/ODP33 (MR2), the slot correspondence |
| `check.py` | Validates A and B, runs the specification on A, validates the result and compares it with B |

## Running it

From the repository root:

```sh
just iadopt-example
```

This runs `check.py`, validates both SSSOM sets with `sssom validate`, and turns the LinkML-Map specification into FAIR Mappings metadata with `fair-mappings parse` (written to `tmp/iadopt-ozone/`). The same checks run in `tests/test_iadopt_example.py`.

## Notes

- Area does not come from A's matrix. Both variables have the matrix atmosphere (`S21:S21S001`).
  Area is implicit in A's property: ACTRIS defines "content" as quantity per unit area.
  So the rule is "A: object of interest + property" to "B: numerator/denominator + property + constraint".
- The property mapping is `skos:narrowMatch`, not exact.
  ACTRIS's column molecular content also includes "the vertical integral from the surface to the top of the atmosphere".
  B moves that into a constraint on area.
- Ozone is NERC `S27:CS003171` in both files, so it needs no mapping.
- Both Turtle files use the same IRI, `ex:O3`, for different decompositions. The SSSOM set needs two IRIs, so it uses `ex:O3_VCP127` and `ex:O3_VDP127`.
- B's Turtle file uses `https://www.wikidata.org/data/Q108914965`. The entity IRI is `http://www.wikidata.org/entity/Q108914965`, which is what the example uses.
- One-to-many between slots: SSSOM maps entities, and slots are entities too (`iop:hasObjectOfInterest`).
  It cannot express a path like hasObjectOfInterest to hasObjectOfInterest/hasNumerator, or a mapping into a composed object.
  That correspondence is in the LinkML-Map specification, which has nested `class_derivations` and constants. The SSSOM row is a `relatedMatch` with `curation_rule: MR2`.
- MR2 as a plain SSSOM row asserts ratio = single everywhere. It only holds when the property implies the denominator, as PDP127 does.
- The specification hard-codes the constraint label.
  This is right for total columns, but ACTRIS uses the same property for partial and stratospheric columns.
- The identifiers are `example.org` placeholders.
