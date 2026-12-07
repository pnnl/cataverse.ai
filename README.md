<img width="4032" height="3024" alt="20260323_121059" src="https://github.com/user-attachments/assets/083ae582-c130-4b94-8c5d-ff89e1482b65" />
# cataverse.ai

cataverse.ai is an automated in situ instrument for catalyst characterization. It runs gas-exposure experiments on catalyst samples under computer control and records infrared spectra, pressure, temperature and mass spectrometry data while the experiment runs.

The platform has two parts:

- `orchestration/` runs experiment protocols and controls the hardware: valves, gas delivery, heating and data logging.
- `ir-spectro-node/` controls the FTIR spectrometer and collects spectra on command from the orchestrator.

Each folder has its own README with setup and usage details.
