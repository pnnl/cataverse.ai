"""Measurement workflow helpers."""

from __future__ import annotations

from datetime import datetime

from .client import (
    do_sample_measurement,
    load_file,
    read_multiple_parameters,
    save_as,
    save_as_scsm,
    unload_file,
)
from .paths import define_paths
from .state import ensure_paths, get_state


def opus_acquire() -> str:
    state = get_state()
    fileid = do_sample_measurement(state.nss_value, state.n)
    if state.paths is None:
        define_paths()
    paths = ensure_paths(state)
    state.all_fileids.append(fileid)
    file_name = fileid.split("\\")[-1][:-3]

    save_as(fileid, file_name, paths.lg_refl)
    save_as_scsm(fileid, file_name)
    unload_file(fileid)
    load_file(fileid.split('"')[1])

    inst_params = read_multiple_parameters(fileid, "lgRefl", "DATTIMPKANSS")
    if inst_params is None or len(inst_params) < 5:
        raise ValueError("Failed to read instrument parameters.")
    dat_in = datetime.strptime(inst_params[1][4:], "%d/%m/%Y").date()
    dat_out = dat_in.strftime("%m/%d/%Y")
    dat = datetime.strptime(dat_out, "%m/%d/%Y").date()

    tim = datetime.strptime(inst_params[2][4:].split()[0], "%H:%M:%S.%f")
    pka = inst_params[3][4:]
    nss = inst_params[4][4:]

    with open(paths.read_params_file, "a") as file:
        file.write(f"{fileid}, {dat}, {tim.time()}, {pka}, {nss}\n")

    for file in state.all_fileids[:-10]:
        unload_file(file)
    return fileid
