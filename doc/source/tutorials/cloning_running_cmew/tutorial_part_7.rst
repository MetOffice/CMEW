.. (C) Crown Copyright 2026, Met Office.
.. The LICENSE.md file contains full licensing details.

Inspect the output
------------------

|CMEW| outputs images to webpages.
The style of the pages will be determined by whether the assessment tool was AutoAssess or ESMValTool.

1) Explore the ``cylc-run`` directory
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: On the command line, type
   :class: admonition-todo

   .. code-block::

      cd ~/cylc-run/CMEW/GC5_vs_GC3/
      ls

This takes us to the directory for our tutorial run of |CMEW|,
and displays the contents.

All of the output is in the ``share/outputs`` directory for the run.
Navigate further into this directory:

.. admonition:: On the command line, type
   :class: admonition-todo

   .. code-block::

      cd share/outputs/
      ls

We will find one file and two subdirectories at this level:

* ``index.html``
* ``recipe_radiation_budget_<date and time>``, and
* ``autoassess``.

The first of these is the top level HTML page that links to all the CMEW output, the
second contains our output for the ESMValTool recipe ``radiation_budget``,
and the third contains all AutoAssess output.

2) Open the CMEW results
~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: On the command line, type
   :class: admonition-todo

   .. code-block::

      gio open index.html

This will open an internet browser window displaying three links for CMEW output.
The first is the link to the AutoAssess results, the second a link to the Validation
Note (which will not work as it has not been selected in the "Assessment Areas"
section of the Rose GUI earlier on), and the third is a link to the ESMValTool
Radiation Budget results.

.. image:: images/toplevel_output.png
   :alt: An image of a webpage with the title
         "A comparison of my mode run against a previous version",
         with subtitles "u-az513, u-cw673, u-bv526"
         and "Period: 2 years from 1993/12/01", three blue links with the texts
         "AutoAssess", "Validation Note" and "ESMValTool: Radiation Budget".
   :width: 600px

3) Explore the AutoAssess results
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: In your internet browser,
   :class: admonition-todo

   Click on the link ``AutoAssess``

This will open the webpage displaying output for the AutoAssess area ``monsoon``.
No images show in the other areas, because we did not select them in the
"Assessment Areas" section of the Rose GUI earlier on.

.. image:: images/autoassess_output.png
   :alt: An image of a webpage with the title
         "A comparison of my mode run against a previous version",
         with subtitles "u-cw673 vs. u-bv526 (reference)"
         and "1992/12/01 to 1994/12/01",
         a blue link with text "Validation Note",
         and the top of a graph under the section header "Monsoon".
         An enlargement of the graph's legend displays the text
         "Vs A GC 3.1 reference run (u-bv526), CMEW tutorial model run (u-cw673)".
   :width: 600px

We read the title *A comparison of my model run against a previous version*,
which we noted earlier in the tutorial.

We can also note that a link has been created to the Validation Note ("ValNote"),
but as we did not select ``valnote`` as an assessment area earlier,
this will not lead us to any further output.

4) Explore the ESMValTool Radiation Budget results
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: In your internet browser,
   :class: admonition-todo

   Click on the link ``ESMValTool: Radiation Budget``

The browser now displays outputs for the ESMValTool recipe ``radiation_budget``.
To display the plots produced, we must scroll about two thirds of the way down the page.

.. image:: images/esmvaltool_output.png
   :alt: An image of a webpage section with the title
         "Single_Value_Radiation_Budget",
         with three graphs displayed.
         An enlargement of each graph's title in turn displays the texts
         "Radiation budget for ACCESS-CM2 for comparison",
         "Radiation budget for A GC 3.1 reference run", and
         "Radiation budget for CMEW tutorial model run".
   :width: 600px

Here we will notice an *extra* graph, for dataset "ACCESS-CM2",
that we did not enter into our datasets section earlier on.
Let's find out where the instruction to include this dataset came from.

Now we will navigate to the CMIP6 dataset information in the Rose GUI.
Under the section **Datasets**:

.. admonition:: In the Rose GUI, click
   :class: admonition-todo

   * the arrow next to **Extra CMIP6 datasets for ESMValTool**, then
   * the option **1**.

   .. dropdown:: Where is this option?

      .. image:: images/extra_cmip6_dataset.png
         :alt: An image of the Rose GUI showing the "suite conf" expanded,
               the "Datasets" section expanded,
               the "Extra CMIP6 datasets for ESMValTool" section selected,
               and the section "1" highlighted.
         :width: 600px

We can confirm that details for the ACCESS-CM2 dataset were also present in the configuration.

.. note::
   Currently, |CMEW| will only successfully include a CMIP6 dataset in an ESMValTool recipe
   if all the necessary data already exists locally.
   The data for running the radiation budget recipe for the CMIP6 model ACCESS-CM2
   had already been added to drives at the Met Office.

**Congratulations, you have now finished the CMEW tutorial!**
