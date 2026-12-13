# UnlimitedBD Resolve Render Manager

Created and owned by Shoukhin.

Normalize Resolve render queue status and optionally enqueue one explicitly authorized render job in a dedicated scratch project.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use --inspect to check a live Resolve queue read-only. Trusted local scripts may explicitly call core.enqueue with an approved scratch project and current timeline, a new output directory and configured output codec. Do not use it on production projects. It does not start rendering.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Job state fixtures or active Resolve project; explicit scratch project, timeline and fresh destination directory for queue creation.

Output: Conservative completion report, actual read-only queue observations, or one queued job identifier.

Limitations: Queue creation is an explicit operation; does not start, cancel or delete rendering. It uses the current format and codec; the operator must configure and verify these. No automatic retries after uncertain calls. No claim of unattended production render certification.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#DavinciResolve #RenderQueue #Delivery #Rendering #Monitoring #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
