# Data / Datos

Raw data is **not** included in this repository. Each dataset belongs to its authors and is downloaded from its original source. Derived per-epoch results are in [`../results`](../results).

Los datos crudos **no** están incluidos. Cada conjunto pertenece a sus autores y se descarga de su fuente original. Los resultados derivados por época están en [`../results`](../results).

| Dataset | Used for / Uso | Source / Fuente | License / Licencia |
| --- | --- | --- | --- |
| Sleep-EDF Expanded (Kemp et al.) | F and I by sleep stage, 2 channels | [PhysioNet](https://physionet.org/content/sleep-edfx/1.0.0/), downloaded automatically by MNE | See dataset page |
| HMC Sleep Staging (Alvarez-Estevez & Rijsman) | F, I and ρ by sleep stage, 4 channels; preregistered confirmation | [PhysioNet](https://physionet.org/content/hmc-sleep-staging/1.1/) | See dataset page |
| Ketamine TMS-EEG (Farnes et al., PLOS ONE) | Perturbational K, F and ρ, ketamine vs wake | [Dryad, doi:10.5061/dryad.j9kd51c9q](https://datadryad.org/dataset/doi:10.5061/dryad.j9kd51c9q) | CC0 (Dryad) |
| DREAM: Tononi Serial Awakenings (Siclari et al.) | F, ρ and I vs reported experience in N2 | [Monash Bridges, doi:10.26180/23306054](https://doi.org/10.26180/23306054) | CC-BY-4.0 |
| DREAM: Zhang & Wamsley 2019; DeGennaro Multiple awakenings | Replication of the N2 result | [doi:10.6084/m9.figshare.22226692](https://doi.org/10.6084/m9.figshare.22226692), [doi:10.6084/m9.figshare.22086266](https://doi.org/10.6084/m9.figshare.22086266) | See dataset pages (DREAM database, CC-BY-4.0 for its metadata) |

## Folder layout / Estructura esperada

```
data/
  hmc/                        SN001.edf, SN001_sleepscoring.edf, ...
  ketamina/Farnes_et_al_PLOS_ONE_Dryad/   evoked/, spontaneous/
  dream/Tononi Serial Awakenings/         Data/, Records.csv, ...
```

Paths can be changed with environment variables / Las rutas se pueden cambiar con variables de entorno:

| Variable | Default |
| --- | --- |
| `HMC_CARPETA` | `src/hmc` (frozen script; set it to `data/hmc`) |
| `KETAMINA_DATOS` | `data/ketamina/Farnes_et_al_PLOS_ONE_Dryad` |
| `DREAM_DATOS` | `data/dream/Tononi Serial Awakenings` |
| `RESULTADOS` | `results/` |
| `MNE_DATA` | MNE default (Sleep-EDF download cache) |

`analizar_hmc.py` and `medidas_kf.py` are kept byte-identical to the frozen, preregistered versions (see [`../preregistro`](../preregistro)), which is why `analizar_hmc.py` keeps its original default path.

`analizar_hmc.py` y `medidas_kf.py` se conservan idénticos a las versiones congeladas del prerregistro, por eso `analizar_hmc.py` mantiene su ruta original por defecto.

## Notes / Notas

- HMC record SN014 does not exist in the published dataset.
- The Dryad download requires a free account and an API token.
- La descarga de Dryad requiere una cuenta gratuita y un token de API.
