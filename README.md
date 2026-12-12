# UnlimitedBD GPU Resource Guardian

Created and owned by Shoukhin.

Evaluate GPU job admission against protected AI workload observations, freshness, minimum free VRAM reserve and explicit GPU eligibility.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use --collect TRUSTED_NVIDIA_SMI to read inventory. Collection defaults to protected and ineligible until an independent operator classifies each GPU. Never use admission output as proof of a GPU lock.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: GPU inventory, observation timestamps, protected workload declarations and an explicit requested VRAM amount; optional local nvidia-smi inventory.

Output: Conservative admission recommendation and denial reasons.

Limitations: Advisory only; no GPU reservation, process termination, model eviction or render dispatch. GPU observations can race, and free memory alone does not guarantee performance. Never substitute for an exclusive scheduler.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Gpu #Nvidia #ResourceManagement #AiInference #RenderFarm #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
