# (C) Crown Copyright 2026, Met Office.
# The LICENSE.md file contains full licensing details.
import argparse
from pathlib import Path

from cmewpy.extract_variable_cubes.extract_variable_cubes import (
    extract_variable_cubes,
)


def parse_args_for_extract_variable_cubes(arguments):
    """
    Return the names and values of the command line arguments for
    :func:`main_for_extract_variable_cubes`.

    Parameters
    ----------
    arguments : :obj:`list` of :obj:`str`
        The command line arguments to be parsed.

    Returns
    -------
    :class:`argparse.Namespace`
        The names and values of the command line arguments.
    """
    parser = argparse.ArgumentParser(
        description=(
            "Overwrite each NetCDF file with the single cube "
            "for the requested variable."
        ),
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "--root_dir",
        type=Path,
        help="The full path to the reorganised data directory.",
    )
    parser.add_argument(
        "--model_runs_yml_fp",
        type=Path,
        help="The full path to the YAML file containing the model runs.",
    )
    parser.add_argument(
        "--variables_dir",
        type=Path,
        help=(
            "The full path to the directory containing the "
            "`variables_<dataset>.txt` files."
        ),
    )

    return parser.parse_args(arguments)


def main_for_extract_variable_cubes(arguments=None):
    """
    Overwrite each NetCDF file with the single cube
    for the requested variable.

    Parameters
    ----------
    arguments : :obj:`list` of :obj:`str`
        The command line arguments to be parsed.
    """
    # Parse the arguments.
    args = parse_args_for_extract_variable_cubes(arguments)

    # Run the code.
    print(f"root_dir: {args.root_dir}")
    print(f"model_runs_yml_fp: {args.model_runs_yml_fp}")
    print(f"variables_dir: {args.variables_dir}")
    extract_variable_cubes(
        args.root_dir,
        args.model_runs_yml_fp,
        args.variables_dir,
    )
