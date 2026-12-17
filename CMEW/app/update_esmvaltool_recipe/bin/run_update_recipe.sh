#!/usr/bin/env bash
# (C) Crown Copyright 2022-2026, Met Office.
# The LICENSE.md file contains full licensing details.
set -euxo pipefail

# Wrapper to fetch, locate, move and update the ESMValTool recipe for the
# update_esmvaltool_recipe Rose app. Recipes are located by searching the
# list of ESMValTool recipes, as they may be in subfolders.

# The following one-liner locates the ESMValTool recipe path by searching the
# list of available recipes for the one matching the CYLC_TASK_PARAM_recipe
# variable, selecting the valid line, and removing any leading bullet points
# and trailing colons. This is necessary to obtain the full path to the recipe
# file in cases where it is located in a subfolder within the ESMValTool
# recipes directory, e.g. 'monitor/recipe_monitor.yml'
ESMVALTOOL_RECIPE_PATH=$(cmew-esmvaltool-env esmvaltool recipes list | grep "$CYLC_TASK_PARAM_recipe.yml" | tail -n 1 | sed "s/^ • //" | sed 's/:.*$//')
cmew-esmvaltool-env esmvaltool recipes get "$ESMVALTOOL_RECIPE_PATH"
ESMVALTOOL_RECIPE_NAME=${ESMVALTOOL_RECIPE_PATH##*/}

mkdir -p "$(dirname $RECIPE_PATH)"


mv "$ESMVALTOOL_RECIPE_NAME" "$RECIPE_PATH"

cmew-esmvaltool-env update_recipe_file \
  --recipe_path "$RECIPE_PATH" \
  --model_runs_yml_fp "${DATASETS_LIST_DIR}/model_runs.yml" \
  --cmip6_datasets_yml_fp "${DATASETS_LIST_DIR}/cmip6_datasets.yml" \
  --recipe_id "$CYLC_TASK_PARAM_recipe"

cmew-esmvaltool-env get_variables_from_recipe \
  --recipe_path "$RECIPE_PATH" \
  --output_filepath "$RECIPE_VARIABLES_PATH"
