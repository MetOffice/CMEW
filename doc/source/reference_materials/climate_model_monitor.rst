.. (C) Crown Copyright 2026, Met Office.
.. The LICENSE.md file contains full licensing details.

Climate Model Monitor
=====================

CMEW has been extended so that it can be configured as a Climate Model Monitor
(CMM). In this configuration, CMEW standardises the output of one or more
model runs using CDDS and then runs ESMValTool monitoring diagnostics on the
standardised data, comparing the runs against each other and against CMIP6
reference data.

This page describes what has been changed in CMEW to support this, and how to
configure CMEW to run as the CMM.

The CMM recipe
--------------

The CMM uses the ``recipe_mo_model_monitor`` ESMValTool recipe. This recipe was
developed for the CMM, using ESMValTool's ``recipe_monitor`` as a starting
point, and is currently stored in the ESMValTool branch mo_model_monitor_.

The example configuration below compares two UKESM1-0-LL runs, ``u-dr725`` and
``u-ds902``, for 3150-3159 against CMIP6 reference data. The recipe's
diagnostics include:

* global climatology maps, including eastward wind at 200 and 500 hPa;
* annual-cycle and time-series plots, including Niño 3 and Niño 3.4 indices;
* Arctic and Antarctic climatology maps and mixed-layer-depth summaries;
* monthly sea-ice-concentration climatologies.

The recipe uses MPI-ESM1-2-LR and MPI-ESM1-2-HR as CMIP6 reference datasets.


What has changed in CMEW
------------------------

Workflow
^^^^^^^^

* ``recipe_mo_model_monitor`` is a new choice for ``ASSESSMENT_AREAS``. It is
  run with ESMValTool.
* A new ``extract_variable_cubes`` task runs after the standardised data has
  been reorganised and before ESMValTool is run. Some of the NetCDF files
  produced by CDDS contain several cubes with different time coordinates, which
  causes ESMValCore's concatenation of files to fail. The task reads the
  variables CDDS produced for each model run and overwrites each of the
  corresponding files so that it contains only the cube for the requested
  variable. Meaningful error messages are provided when this is not possible.
* Recipes are now located by searching the list of available ESMValTool
  recipes. This allows CMEW to use recipes that are stored in a subdirectory of
  the ESMValTool recipes directory, such as ``monitor/``.
* ESMValTool output is written to ``$HOME/esmvaltool_output``.

CDDS configuration
^^^^^^^^^^^^^^^^^^

* The CDDS request defaults now skip the CDDS quality-control step and read
  bespoke model configuration files from ``$HOME/model_configs/``.
* The ``mip_convert`` plugin that CDDS uses can now be set with the new
  ``MIP_CONVERT_PLUGIN`` template variable, for example to ``UKESM1`` for
  UKESM1 model runs. If it is not set, CMEW uses ``HadGEM3`` as before.
* An external ``mip_convert`` plugin that extends the plugin above can now be
  set with the new ``MIP_CONVERT_EXTERNAL_PLUGIN`` template variable. If it is
  not set, no external plugin is used.
* Many more variables are available to CDDS. The variables the monitor needs
  from the atmosphere (``apm``), sea-ice (``inm``) and ocean
  (``onm/grid-T``) streams have been added to the stream definitions in
  ``config_create_cdds_config.py``.
* A custom external ``mip_convert`` plugin,
  ``cmewpy/create_cdds_config/cmew_ukesm1_plugin.py``, is provided. It extends
  the ``UKESM1`` plugin and makes the ``Amon/ua`` mapping available for model
  runs that provide eastward wind on 17 pressure levels (see
  `Optional wind-variable support`_).

ESMValTool configuration
^^^^^^^^^^^^^^^^^^^^^^^^

* The ``ROOTPATH_CMIP6`` template variable is now passed to ESMValTool, where
  it replaces the root path of the site's local CMIP6 data source.
* The new ``ESGF_DOWNLOAD_DIR`` template variable is the directory into which
  ESMValTool downloads CMIP6 data that is not available locally. It is added
  to the ESMValTool site configuration as an ESGF data source with a lower
  priority than the local data sources, so the monitor can retrieve its
  reference datasets automatically.


How to configure CMEW as the CMM
--------------------------------

Prerequisites
^^^^^^^^^^^^^

* CDDS, with the version specified by the ``CDDS_VERSION`` template variable
  and a configured software environment, is required for data standardisation.
  The version must support external ``mip_convert`` plugins.
* UKESM1 runs with sea-ice components also need bespoke model configuration
  files under ``$HOME/model_configs/``. These are not provided by CMEW. See
  ``~jonathan.lillis/model_configs/`` for an example.
* The model runs must be available to CDDS in the same way as for any other
  CMEW workflow.

.. list-table:: Inputs needed by CDDS that are not supplied by CMEW
   :header-rows: 1

   * - Input
     - Location
     - Purpose
   * - Bespoke model configuration files for UKESM1.x runs with sea ice components
     - ``$HOME/model_configs/``, set by ``model_params_dir`` in the CDDS
       request defaults.
     - Provide UKESM1 model configuration to the converter.

Template variables
^^^^^^^^^^^^^^^^^^

In the ``[template variables]`` section of your ``rose-suite.conf``, set the
following values. The ``ESMVALTOOL_BRANCH`` setting is commented out by default
(``!!``), so make sure it is enabled:

.. code-block:: ini

  [template variables]
  ASSESSMENT_AREAS=['recipe_mo_model_monitor']
  ESMVALTOOL_BRANCH="mo_model_monitor"
  MAX_PARALLEL_TASKS=20
  MIP_CONVERT_PLUGIN="UKESM1"
  NUMBER_OF_YEARS=2
  START_YEAR=3150
  USE_ESMVALTOOL_BRANCH=true

``USE_ESMVALTOOL_BRANCH`` and ``ESMVALTOOL_BRANCH`` make CMEW use the
ESMValTool branch containing the CMM recipe. Change ``START_YEAR`` and
``NUMBER_OF_YEARS`` to select the period to monitor. ``MIP_CONVERT_PLUGIN``
selects the ``mip_convert`` plugin that CDDS uses to standardise the model runs;
``UKESM1`` is appropriate for the UKESM1 runs in the example.

Model runs
^^^^^^^^^^

Replace the example ``[namelist:cmip6_datasets(1)]``,
``[namelist:model_runs(experiment)]`` and ``[namelist:model_runs(reference)]``
sections in ``rose-suite.conf`` with your model runs. For example:

.. code-block:: ini

  [namelist:model_runs(cmm1)]
  calendar="360_day"
  experiment_id="amip"
  label_for_plots="u-ds902/CH4-jules scaling"
  model_id="UKESM1-0-LL"
  suite_id="u-ds902"
  variant_label="r1i1p1f1"
  model_configuration="UKESM"
  resolution="low"

  [namelist:model_runs(reference)]
  calendar="360_day"
  experiment_id="amip"
  label_for_plots="u-dr725/UKESM1p3+C7 volc+solar+CH4+GHG"
  model_id="UKESM1-0-LL"
  suite_id="u-dr725"
  variant_label="r5i1p1f3"
  model_configuration="UKESM"
  resolution="low"

No ``cmip6_datasets`` sections are needed; the CMIP6 reference datasets are
defined in the recipe. The ``experiment_id``, ``model_id`` and
``variant_label`` options are not described in CMEW's Rose metadata, so the
Rose Edit GUI may report them as unknown options. This does not affect the
workflow.

Site configuration
^^^^^^^^^^^^^^^^^^

Set the following template variables in your site configuration file in the
``opt/`` directory (for the Met Office, ``opt/rose-suite-metoffice.conf``):

* ``ROOTPATH_CMIP6``: the directory containing the ``CMIP6`` directory, with
  the structure expected by the site's data source in ESMValCore. Locally
  available CMIP6 reference data is read from here.
* ``ESGF_DOWNLOAD_DIR``: the directory that ESMValTool downloads missing CMIP6
  data into. This can be the same as ``ROOTPATH_CMIP6``.

For example:

.. code-block:: ini

  ROOTPATH_CMIP6="$DATADIR/climate_data"
  ESGF_DOWNLOAD_DIR="$DATADIR/climate_data"

``flow.cylc`` currently sets the ``spice`` platform and Slurm directives
(``--ntasks`` from ``MAX_PARALLEL_TASKS``, ``--time = 120`` and ``--mem = 60G``)
for all tasks, as ESMValTool and CDDS need considerably more resources than the
CMEW defaults when running the monitor. Edit these if you are running on a
different platform.

Optional wind-variable support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The monitor recipe uses eastward wind (``ua``) and geopotential height (``zg``)
on pressure levels. The test suites produce these fields on 17 pressure levels,
while the default MIP tables expect 19. To use model runs that provide 17
levels, point your workflow at a copy of the MIP tables that uses 17 pressure
levels by setting ``MIP_TABLE_DIR`` in your site configuration file. For now,
these tables are stored in Jonathan Lillis' data directory:

.. code-block:: ini

  MIP_TABLE_DIR="/data/users/jonathan.lillis/mip_tables/0.0.25/"

This replaces the default value at the Met Office,
``~cdds/etc/mip_tables/GCModelDev/0.0.25``.

You must also enable the custom plugin that maps ``ua`` to the 17-level data
by setting ``MIP_CONVERT_EXTERNAL_PLUGIN`` in the ``[template variables]``
section of your ``rose-suite.conf``. This extends the plugin set by
``MIP_CONVERT_PLUGIN``, which must be ``UKESM1``:

.. code-block:: ini

  [template variables]
  MIP_CONVERT_PLUGIN="UKESM1"
  MIP_CONVERT_EXTERNAL_PLUGIN="cmew_ukesm1_plugin"

The plugin currently supplies only the ``Amon/ua`` mapping required by the
recipe. The ``Amon/zg`` stream is listed as requiring a plugin extension, so
``zg`` support is not complete. Runs that do not request these wind variables
do not need the MIP-table override or the external plugin, and should keep the
default ``MIP_TABLE_DIR`` and leave ``MIP_CONVERT_EXTERNAL_PLUGIN`` unset.

Running the monitor
^^^^^^^^^^^^^^^^^^^

Once the configuration is complete, run CMEW as normal. For the CMM, the
workflow:

#. retrieves the recipe from the configured ESMValTool installation and adds
   the model-run definitions;
#. creates CDDS requests and variable lists, standardises each model run, and
   reorganises the resulting files;
#. runs ``extract_variable_cubes``;
#. runs the ESMValTool diagnostics.

Viewing the output
------------------

ESMValTool writes the output of the monitor to ``$HOME/esmvaltool_output``,
rather than to the ``share`` directory of the workflow used for other CMEW
recipes. Each run creates a new directory named after the recipe and the time
the run started:

.. code-block:: text

  $HOME/esmvaltool_output/recipe_mo_model_monitor_<YYYYMMDD>_<HHMMSS>/

Because this directory is outside the workflow directory, it is not removed
when the workflow is cleaned, and repeated runs accumulate here.

Finding ``index.html``
^^^^^^^^^^^^^^^^^^^^^^

The ``index.html`` file generated by ESMValTool is at the top level of the run
directory, alongside the ``plots``, ``preproc``, ``work`` and ``run`` subdirectories. It
links to every plot produced by the recipe, grouped by diagnostic.

To find the most recent run, list the output directory with the newest first:

.. code-block:: bash

  ls -td $HOME/esmvaltool_output/recipe_mo_model_monitor_*/ | head -n 1

To open the page in a browser on a Linux desktop, run:

.. code-block:: bash

  gio open "$(ls -td $HOME/esmvaltool_output/recipe_mo_model_monitor_*/ | head -n 1)index.html"

If you cannot find the directory, the full path to ``index.html`` is also
printed in the job log of the ESMValTool task:
``~/cylc-run/CMEW/<workflow name>/log/job/1/run_evaluation_tool_esmvaltool_recipe_mo_model_monitor/01/job.out``.

If the run fails, the ``run`` subdirectory of the run directory contains
``main_log.txt``, a record of the ESMValTool run, and ``recipe_mo_model_monitor_filled.yml``,
the recipe with all of its datasets and files resolved.
