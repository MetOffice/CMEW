#!/usr/bin/env python
# (C) Crown Copyright 2024-2026, Met Office.
# The LICENSE.md file contains full licensing details.
"""Update datasets in an ESMValTool recipe."""
import logging
import os
import sys
from typing import Any

import yaml

logging.basicConfig(level=logging.INFO, stream=sys.stdout)
filename = os.path.basename(__file__)
logger = logging.getLogger(filename)


def load_yaml(file_path: str) -> dict[str, Any]:
    """Load YAML contents from ``file_path``.

    Parameters
    ----------
    file_path : str
        Path to the YAML file.

    Returns
    -------
    dict[str, Any]
        The parsed YAML contents.
    """
    logger.debug("Loading %s", file_path)
    with open(file_path, "r", encoding="utf-8") as file_handle:
        return yaml.safe_load(file_handle)


def remove_datasets_contents(recipe: dict[str, Any]) -> dict[str, Any]:
    """Clear the recipe's datasets section before rebuilding it.

    Parameters
    ----------
    recipe : dict[str, Any]
        Recipe contents. Modified in place.

    Returns
    -------
    dict[str, Any]
        The recipe with ``datasets`` set to an empty list.
    """
    logger.debug("Emptying the recipe datasets section")
    recipe["datasets"] = []
    return recipe


def remove_additional_datasets(recipe: dict[str, Any]) -> dict[str, Any]:
    """Remove additional datasets from recipe variables.

    Parameters
    ----------
    recipe : dict[str, Any]
        Recipe contents. Modified in place.

    Returns
    -------
    dict[str, Any]
        The recipe with ``additional_datasets`` removed from every variable
        of every diagnostic.
    """
    logger.debug("Removing additional datasets from the recipe")
    for diagnostic in recipe["diagnostics"].values():
        for variable in diagnostic["variables"].values():
            variable.pop("additional_datasets", None)
    return recipe


def construct_datasets_contents(
    datasets: list[dict[str, dict[str, Any]]],
) -> list[dict[str, Any]]:
    """Convert CMEW model metadata to ESMValTool dataset entries.

    The ``calendar`` and ``suite_id`` keys are dropped. ``label_for_plots``,
    ``model_id``, ``variant_label`` and ``experiment_id`` are renamed to
    ``alias``, ``dataset``, ``ensemble`` and ``exp`` respectively.

    Parameters
    ----------
    datasets : list[dict[str, dict[str, Any]]]
        Groups of datasets, each mapping a dataset name to its CMEW metadata.
        The dataset dictionaries are modified in place.

    Returns
    -------
    list[dict[str, Any]]
        One ESMValTool dataset entry per dataset, in input order.
    """
    logger.debug("Constructing ESMValTool dataset entries")
    key_mapping = {
        "label_for_plots": "alias",
        "model_id": "dataset",
        "variant_label": "ensemble",
        "experiment_id": "exp",
    }
    unwanted_keys = ["calendar", "suite_id"]
    recipe_datasets = []
    for dataset_group in datasets:
        for dataset in dataset_group.values():
            for key in unwanted_keys:
                dataset.pop(key, None)
            for old_key, new_key in key_mapping.items():
                if old_key in dataset:
                    dataset[new_key] = dataset.pop(old_key)
            recipe_datasets.append(dataset)
    return recipe_datasets


def add_datasets_contents(
    recipe: dict[str, Any], datasets: list[dict[str, Any]]
) -> dict[str, Any]:
    """Set the recipe's datasets section.

    Parameters
    ----------
    recipe : dict[str, Any]
        Recipe contents. Modified in place.
    datasets : list[dict[str, Any]]
        ESMValTool dataset entries.

    Returns
    -------
    dict[str, Any]
        The recipe with ``datasets`` set to ``datasets``.
    """
    logger.debug("Adding datasets to the recipe")
    recipe["datasets"] = datasets
    return recipe


def write_yaml(contents: dict[str, Any], target_path: str) -> None:
    """Write YAML contents to ``target_path``.

    The file is overwritten, using block style and sorted keys.

    Parameters
    ----------
    contents : dict[str, Any]
        Contents to write.
    target_path : str
        Path of the file to write.
    """
    with open(target_path, "w", encoding="utf-8") as file_handle:
        yaml.dump(
            contents,
            file_handle,
            default_flow_style=False,
            sort_keys=True,
        )


def update_recipe_file(
    recipe_path: str,
    model_runs_yml_fp: str,
    cmip6_datasets_yml_fp: str,
    recipe_id: str,
) -> None:
    """Replace recipe datasets with configured model and CMIP6 datasets.

    The recipe is rewritten in place. For the ``correlation`` recipe the
    ``additional_datasets`` of each variable are also removed, because the
    datasets are now defined at the top level of the recipe.

    Parameters
    ----------
    recipe_path : str
        Path to the recipe file, which is overwritten.
    model_runs_yml_fp : str
        Path to the YAML file defining the model runs.
    cmip6_datasets_yml_fp : str
        Path to the YAML file defining the CMIP6 datasets.
    recipe_id : str
        Identifier of the recipe, for example ``correlation``.
    """
    recipe = load_yaml(recipe_path)
    model_runs = load_yaml(model_runs_yml_fp)
    cmip6_datasets = load_yaml(cmip6_datasets_yml_fp)

    recipe = remove_datasets_contents(recipe)
    if recipe_id == "correlation":
        recipe = remove_additional_datasets(recipe)

    datasets = construct_datasets_contents([model_runs, cmip6_datasets])
    recipe = add_datasets_contents(recipe, datasets)
    write_yaml(recipe, recipe_path)
