.. (C) Crown Copyright 2026, Met Office.
.. The LICENSE.md file contains full licensing details.

Model IDs, variables and STASH codes
====================================

For AutoAssess areas,
model data is extracted from MASS according to the same AutoAssess code it has always used.

For ESMValTool recipes, |CMEW| standardises data using |CDDS|,
the Met Office's Climate Data Dissemination System.
|CDDS| holds configurations for various Met Office models,
including the expressions for creating CMIP variables from STASH codes.
In order to use |CDDS|, |CMEW| assigns a model ID to each model development run.

Model ID
--------

|CDDS| uses the value of the model ID to determine resource requirements.
The model ID must be a value known to |CDDS|,
and so |CMEW| chooses a value from a finite list,
depending on the user input for fields ``model_configuration`` and ``resolution``.
The dictionary determining this assignment can be found in the following function::

    CMEW.cmewpy.cmewpy.centralise_evaluation_metadata.add_datasets_to_share.determine_model_id

The value assigned can be seen in some CMEW outputs.
For example, in this graph produced by the radiation budget ESMValTool recipe,
the experiment dataset was assigned ``HadGEM3-GC5E-LL``.

.. image:: images/model_id_in_picture.png
   :alt: An image of a bar chart with the title
         "Radiation budget for experiment dataset",
         with a red box drawn to highlight the image's filepath,
         and that filepath showing that the image has been named
         "HadGEM3-GC5E-LL.png".
   :width: 500px


Note that, as mention in :doc:`/how-to_guides/configuring_datasets`,
the radiation budget ESMValTool recipe will fail
if more than one dataset has been assigned the same model ID.
To get around this limitation, we could select, say,
"GC5" as the ``model_configuration`` for one dataset and "GC6" for the other,
as these have similar resource requirements,
bearing in mind the following discussion of variable mappings.

Variables and STASH codes
-------------------------

Expressions (calculations with STASH codes) for variables are determined by CDDS
with functions and facets described by the terms "conversion" and "mip_convert"
in the |CDDS| request file (the file controlling the CDDS run).
We can find the request files for any |CMEW| run in the directory
``<CMEW_run_directory>/share/etc``, named ``request_<dataset>``.

Historically, |CMEW| used the |CDDS| built-in mappings for "HadGEM3",
which can be found in the following |CDDS| GitHub repository:
https://github.com/MetOffice/CDDS/tree/main/mip_convert/mip_convert/plugins/hadgem3/data

However, this did not enable the radiation budget recipe to work for GC6 runs,
as the following STASH code (needed for variable ``rlut``, among others)
was not produced:

.. image:: images/rlut_mapping.png
   :alt: An image of a section of code containing the line
         "expression = m01s03i332[lbproc=128]"
   :width: 300px


As a result, |CMEW| contains its own mappings plugin for |CDDS|,
the expressions for which can be found at
``CMEW/cmewpy/cmewpy/cmew_mappings/data/CMEW_mappings.cfg``.
Note that although this plugin are always present, it is **not always used**.

The code determining which mappings plugin to use is in the function
``CMEW.cmewpy.cmewpy.create_cdds_config.create_request_file.create_request``,
in the form of the following condition::

    # Check what type of model the request is for, for variable mappings
    if dataset_metadata["model_configuration"] in ["GC5", "GC6"]:
        # Use custom variable mappings for GC5 and GC6
        mip_convert_plugin = "CMEW"
        request["conversion"][
            "mip_convert_external_plugin"
        ] = "cmew_mappings.CMEW_plugin"
        request["conversion"][
            "mip_convert_external_plugin_location"
        ] = mip_convert_plugin_dir
    else:
        # Use standard HadGEM3 mappings for everything else
        mip_convert_plugin = "HadGEM3"
    request["conversion"]["mip_convert_plugin"] = mip_convert_plugin

Here is an image of the relevant section of each type of request file produced:

.. image:: images/compare_requests.png
   :alt: An image of two different text files,
         one with an entry for model_id starting "UKESM"
         and a "conversion" section without entries for
         "mip_convert_external_plugin", "mip_convert_external_plugin_location",
         and a value for "mip_convert_plugin" of "HadGEM3",
         and the second with an entry for model_id starting "GC5"
         and a "conversion" section containing entries for
         "mip_convert_external_plugin", "mip_convert_external_plugin_location",
         and a value for "mip_convert_plugin" of "CMEW".
   :width: 600px


To run the radiation budget recipe,
if our model run produced STASH code ``m01s03i332``,
we can select a model configuration of "GC3" or "UKESM".
Alternatively, if our model run produced STASH code ``m01s02i205``,
we can select a model configuration of "GC5" or "GC6"
(note that GC5 configurations produced both STASH codes).
