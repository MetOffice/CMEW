# (C) Crown Copyright 2026, Met Office.
# The LICENSE.md file contains full licensing details.
import argparse

from cmewpy.create_esmvaltool_config.create_esmvaltool_config import (
    create_esmvaltool_config,
)


def parse_args_for_create_esmvaltool_config(arguments):
    """
    Return the names and values of the command line arguments for
    :func:`main_for_create_esmvaltool_config`.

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
        description="Setup the configuration for ESMValTool.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "--site_config_defaults_filepath",
        help=(
            "The full path to the YAML file containing the "
            "default site-specific configuration for ESMValTool."
        ),
    )
    parser.add_argument(
        "--user_config_defaults_filepath",
        help=(
            "The full path to the YAML file containing the "
            "default user-specific configuration for ESMValTool."
        ),
    )
    parser.add_argument(
        "--site_local_data_key",
        help=(
            "The site-specific identifier "
            "in the ESMValCore configuration file "
            "`data-hpc-<site_local_data_key>.yml` "
            "in `ESMValCore/esmvalcore/config/configurations` "
            "and also used as a key in the dictionary "
            "[projects][<project>][data][<site_local_data_key>] "
            "in said configuration file."
        ),
    )
    parser.add_argument(
        "--cmew_data_for_esmval_dir",
        help=(
            "The full path to the parent directory "
            "where data processed with CDDS "
            "will be stored for passing to ESMValTool."
        ),
    )
    parser.add_argument(
        "--max_parallel_tasks",
        help="A parallelisation option to feed to ESMValTool.",
    )
    parser.add_argument(
        "--output_dir",
        help=(
            "The full path to the directory "
            "for ESMValTool to write its output."
        ),
    )
    parser.add_argument(
        "--site_config_output_path",
        help=(
            "The full path to the YAML file where the "
            "site-specific configuration for ESMValTool will be written."
        ),
    )
    parser.add_argument(
        "--user_config_output_path",
        help=(
            "The full path to the YAML file where the "
            "user-specific configuration for ESMValTool will be written."
        ),
    )

    parser.add_argument(
        "--esgf_download_dir",
        help=(
            "The full path to the directory "
            "for ESMValTool to download ESGF data."
        ),
    )
    parser.add_argument(
        "--rootpath_cmip6",
        help=(
            "The full path to the root directory of the input CMIP6 data. "
            "If not provided, the site default is used."
        ),
    )

    return parser.parse_args(arguments)


def main_for_create_esmvaltool_config(arguments=None):
    """
    Setup the configuration for ESMValTool.

    Parameters
    ----------
    arguments : :obj:`list` of :obj:`str`
        The command line arguments to be parsed.
    """
    # Parse the arguments.
    args = parse_args_for_create_esmvaltool_config(arguments)

    # Run the code.
    print(
        f"site_config_defaults_filepath: {args.site_config_defaults_filepath}"
    )
    print(
        f"user_config_defaults_filepath: {args.user_config_defaults_filepath}"
    )
    print(f"cmew_data_for_esmval_dir: {args.cmew_data_for_esmval_dir}")
    print(f"site_local_data_key: {args.site_local_data_key}")
    print(f"max_parallel_tasks: {args.max_parallel_tasks}")
    print(f"output_dir: {args.output_dir}")
    print(f"site_config_output_path: {args.site_config_output_path}")
    print(f"user_config_output_path: {args.user_config_output_path}")
    print(f"esgf_download_dir: {args.esgf_download_dir}")
    print(f"rootpath_cmip6: {args.rootpath_cmip6}")
    create_esmvaltool_config(
        args.site_config_defaults_filepath,
        args.user_config_defaults_filepath,
        args.site_local_data_key,
        args.cmew_data_for_esmval_dir,
        args.max_parallel_tasks,
        args.output_dir,
        args.site_config_output_path,
        args.user_config_output_path,
        args.esgf_download_dir,
        args.rootpath_cmip6,
    )
