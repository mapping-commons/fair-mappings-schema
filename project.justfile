## Add your own just recipes here. This is imported by the main justfile.

iadopt_dir := "examples/iadopt-ozone"

# Run the I-ADOPT ozone example: transform A into B, validate the SSSOM sets, write FAIR Mappings metadata
[group('example')]
iadopt-example:
  uv run python {{iadopt_dir}}/check.py
  uv run sssom validate {{iadopt_dir}}/ozone-variables.sssom.tsv
  uv run sssom validate {{iadopt_dir}}/iadopt-patterns.sssom.tsv
  mkdir -p tmp/iadopt-ozone
  uv run fair-mappings parse {{iadopt_dir}}/vcp127-to-vdp127.transformation.yaml -I linkml_map -o tmp/iadopt-ozone/vcp127-to-vdp127.fms.yml
  uv run fair-mappings validate tmp/iadopt-ozone/vcp127-to-vdp127.fms.yml
