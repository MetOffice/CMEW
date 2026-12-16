# (C) Crown Copyright 2026, Met Office.
# The LICENSE.md file contains full licensing details.
import argparse
from pathlib import Path

from cmewpy.send_email.send_email import send_email


def parse_args_for_send_email(arguments):
    """
    Return the names and values of the command line arguments for
    :func:`main_for_send_email`.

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
        description="",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )

    parser.add_argument(
        "--title",
        help="Description of model comparison",
    )

    parser.add_argument(
        "--url",
        type=Path,
        help="Path to location of CMEW output",
    )

    return parser.parse_args(arguments)


def main_for_send_email(arguments=None):
    """
    Send an email with a pre-defined message

    Parameters
    ----------
    arguments : :obj:`list` of :obj:`str`
        The command line arguments to be parsed.
    """
    # Parse the arguments.
    args = parse_args_for_send_email(arguments)

    # Run the code.
    send_email(args.title, args.url)
