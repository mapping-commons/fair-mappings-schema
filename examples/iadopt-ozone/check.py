"""Validate A and B, run the VCP127 -> VDP127 transformation on A and compare with B."""

import sys
from pathlib import Path

import yaml
from linkml.validator import validate
from linkml_map.transformer.object_transformer import ObjectTransformer
from linkml_runtime import SchemaView

HERE = Path(__file__).parent


def load(name):
    return yaml.safe_load((HERE / name).read_text())


def check_valid(label, obj, schema):
    report = validate(obj, str(HERE / schema), "Variable")
    for r in report.results:
        print(f"  {label}: {r.message}")
    return not report.results


a, b = load("variable-a.yaml"), load("variable-b.yaml")
ok = check_valid("A", a, "iadopt-vcp127.schema.yaml")
ok &= check_valid("B", b, "iadopt-vdp127.schema.yaml")

tr = ObjectTransformer()
tr.source_schemaview = SchemaView(str(HERE / "iadopt-vcp127.schema.yaml"))
tr.target_schemaview = SchemaView(str(HERE / "iadopt-vdp127.schema.yaml"))
tr.load_transformer_specification(HERE / "vcp127-to-vdp127.transformation.yaml")
derived = tr.map_object(a, source_type="Variable")

print(yaml.safe_dump(derived, sort_keys=False, allow_unicode=True))
ok &= check_valid("A->B", derived, "iadopt-vdp127.schema.yaml")
if derived == b:
    print("transform(A) == B")
else:
    ok = False
    for k in sorted(set(derived) | set(b)):
        if derived.get(k) != b.get(k):
            print(f"  differs on {k}: {derived.get(k)!r} != {b.get(k)!r}")
sys.exit(0 if ok else 1)
