# hello-python

Example integration template. The manifest format is described in `docs/manifest.md` of the
OFMS integration platform.

Register it in management with:

| Field | Value |
| --- | --- |
| Name | `hello-python` |
| Repository URL | the HTTPS URL of this repository |
| Path | `templates/hello-python` |
| Tag prefix | `v` |

Versions are tags such as `v0.2.0`. The tag version must equal `version` in `ofms.json`.

Version 0.2.0 needs one secret, `DEMO_TOKEN` (any value). The integration only logs whether
it arrived and how long it is, never the value.
