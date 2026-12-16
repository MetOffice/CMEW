# (C) Crown Copyright 2026, Met Office.
# The LICENSE.md file contains full licensing details.
from jinja2 import Template
import yaml
import logging
import os
import sys
import cmewpy
logging.basicConfig(level=logging.INFO, stream=sys.stdout)
filename = os.path.basename(__file__)
logger = logging.getLogger(filename)


def determine_template_vars(dataset_metadata):

    if dataset_metadata["model_id"].startswith("HadGEM3-GC5"):
        template_vars = {
            "parent_location": "base.base_plugin",
            "parent_class": "BaseMappingPlugin",
            "init_string": "'CMEW', data_dir",
        }
    else:
        template_vars = {
            "parent_location": "hadgem3.hadgem3_plugin",
            "parent_class": "HadGEM3MappingPlugin",
            "init_string": "",
        }
    return template_vars


def load_yaml(yaml_path):
    """
    Return the contents of the YAML file.

    Parameters
    ----------
    yaml_path : str
        The full path to the YAML file.

    Returns
    -------
    dict
        The contents of the YAML file.
    """
    with open(yaml_path, "r") as file_handle:
        contents = yaml.safe_load(file_handle)
    logger.debug(f"Contents of {yaml_path}: {contents}")
    return contents


def create_cdds_plugin(dataset, model_runs_yml_fp):
    all_dataset_metadata = load_yaml(model_runs_yml_fp)
    dataset_metadata = all_dataset_metadata[dataset]
    template_vars = determine_template_vars(dataset_metadata)

    template_path = os.path.join(
        os.environ["CYLC_WORKFLOW_RUN_DIR"],
        "app",
        "create_cdds_config",
        "file",
        "plugin_template.j2"
    )
    output_path = os.path.join(
        os.path.dirname(cmewpy.__file__),
        "cmew_mappings",
        "CMEW_plugin.py"
    )

    with open(template_path, "r") as f:
        template = Template(f.read())
        output = template.render(**template_vars)

    with open(output_path, "w") as f:
        f.write(output)
