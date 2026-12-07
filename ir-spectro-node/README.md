# IR Spectroscopy Node

Instrument node for controlling a Bruker FTIR spectrometer. This folder is one node in the cataverse.ai platform.

The node receives measurement requests from the cataverse.ai orchestrator, runs the measurement in OPUS, saves the spectra to disk and replies when the data is collected.

## Requirements

- Python >= 3.12
- Windows (required for the OPUS named pipe)
- [uv](https://docs.astral.sh/uv/) package manager
- Bruker OPUS running with the pipe interface enabled (`\\.\pipe\OPUS`)

## Quick Start

```bash
# Install dependencies
uv sync

# Start the OPUS instrument control server (ZMQ)
python scripts\run_server.py

# Start the Norhof LN2 pump control loop
python scripts\run_norhoff.py
```

## Architecture

The node runs a ZMQ server that accepts commands from the orchestrator. Each message triggers an instrument operation (background or sample measurement), and the server replies with the result.

```
Orchestrator (ZMQ)
    |
    v
server.py          -- message routing and polling loop
    |
    +-- acquisition.py   -- measurement workflow
            |
            +-- client.py        -- low-level OPUS pipe commands
```

### Messages

A measurement request is a JSON object with these keys:

- `foldername`, `filename`: where the data is saved
- `do_bckg`: take a background measurement instead of a sample measurement
- `reset_fileids`: start a new measurement series

The server replies with the OPUS file ID of the new spectrum, or a status message. A message with `end_experiment` set takes a final measurement and closes out the series.

## Project Layout

```
scripts/
  run_server.py                OPUS ZMQ server
  run_norhoff.py               Norhof LN2 pump control

src/
  core/
    config.py                  YAML configuration loader
  instrument/
    main.py                    Server bootstrap
    server.py                  ZMQ message handling and loop
    acquisition.py             Measurement workflow
    client.py                  OPUS named pipe commands
    state.py                   Runtime state
    paths.py                   Output path setup
  utils/
    norhof.py                  LN2 pump control
    delete_files.py            File cleanup

config/
  paths.yaml                   Data directories and server settings
```

## Configuration

`config/paths.yaml` sets the data directories, OPUS file locations and the ZMQ server address. Settings are read by dotted key, for example `config.get_setting("opus.server.port")`.

## Operations Notes

- The server talks to OPUS over the Windows named pipe `\\.\pipe\OPUS`.
- The ZMQ server runs a single polling loop and handles one request at a time.
- The Norhof LN2 pump controller runs as a separate process.
