# Example template repository

This folder shows what a Git repository with OFMS integration templates looks like. Copy its
contents to the root of a **public** repository on GitHub or GitLab (management only reads
public repositories on allowed hosts).

```
README.md
templates/
  hello-python/
    ofms.json   manifest: name, version, runtime, settings schema, secret names, queues
    main.py     the integration
    README.md
```

## Publish a version

Management turns every tag that starts with the template's tag prefix into a version. With
tag prefix `v`, the tag `v0.2.0` is version `0.2.0`, and it must equal `version` in
`templates/hello-python/ofms.json`.

```bash
git add . && git commit -m "feat: hello-python 0.2.0"
git tag v0.2.0
git push origin main v0.2.0
```

A tag is fixed: to change the template, raise `version` in `ofms.json` and push a new tag.

## Use it in OFMS

1. UI, Templates: register the template (name `hello-python`, the HTTPS URL of the
   repository, path `templates/hello-python`, tag prefix `v`).
2. Open the template and import version `0.2.0`.
3. Integrations: deploy it on a worker and fill in the secret `DEMO_TOKEN` (any value).

## More templates

Put each template in its own folder under `templates/`. If several templates share one
repository, give each its own tag prefix (for example `hello-python/v`) so their tags do
not mix.
