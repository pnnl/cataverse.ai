"""Path and configuration helpers for OPUS runs."""

from __future__ import annotations

from dataclasses import dataclass
import os

from ..core import config


@dataclass
class OpusPaths:
    opus_files: str
    opus_calibrations: str
    lg_refl: str
    scsm: str
    read_params_dir: str
    read_params_file: str


def build_paths(foldername: str, filename: str) -> OpusPaths:
    path_opus_files = config.get_path("data.opus_files", foldername)
    path_opus_calibrations = config.get_path("data.opus_calibrations", foldername)
    path_lg_refl = config.get_path("utility.output.lg_refl_output", foldername)
    path_scsm = config.get_path("utility.output.ssc_output", foldername)
    path_read_params = config.get_path(
        "utility.output.read_params_output", foldername
    )

    paths = [
        path_scsm,
        path_lg_refl,
        path_opus_files,
        path_read_params,
        path_opus_calibrations,
    ]
    for path in paths:
        os.makedirs(path, exist_ok=True)

    read_params = os.path.join(path_read_params, filename + ".txt")

    return OpusPaths(
        opus_files=path_opus_files,
        opus_calibrations=path_opus_calibrations,
        lg_refl=path_lg_refl,
        scsm=path_scsm,
        read_params_dir=path_read_params,
        read_params_file=read_params,
    )


def define_paths() -> None:
    from .state import get_state

    state = get_state()
    if state.foldername is None or state.filename is None:
        raise RuntimeError("Foldername/filename not set before path resolution.")
    state.paths = build_paths(state.foldername, state.filename)
