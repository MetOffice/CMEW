.. (C) Crown Copyright 2026, Met Office.
.. The LICENSE.md file contains full licensing details.

Monitor the workflow
--------------------

Depending on the assessment areas, number of years,
model resolution, and various other factors,
|CMEW| may take anywhere from a few minutes to several hours to run.

In this section, we will use the Cylc GUI to monitor the progress of |CMEW|.

1) Open the Cylc GUI
~~~~~~~~~~~~~~~~~~~~

.. admonition:: On the command line, type
   :class: admonition-todo

   .. code-block::

      cylc gui

After a few seconds, an internet browser window will open.
Unless you are already logged in, you will be prompted to enter your username and password.

At the Met Office,

* your username is of the form **firstname.lastname**.
* your password is the password you use to log on to your laptop and the VDI.

Once these details have been entered, a dashboard will display all running |Cylc| workflows.

2) Inspect the |CMEW| workflow
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On the left hand side, you will notice a workflow called "CMEW/GC5_vs_GC3".

.. image:: images/cylc_gui_cmew_run.png
   :alt: An image of the Workflows panel
         of the Cylc GUI showing,
         under the heading "cdds_CMEW",
         the text "GC5_vs_GC3_u-bv526"
         and "GC5_vs_GC3_u-cw673",
         all above the text "CMEW/GC5_vs_GC3".
   :width: 200px

The "play" arrow [triangle] to the left of the workflow name indicates that the workflow is still running.

.. admonition:: In the Cylc GUI, click
   :class: admonition-todo

   * the text "CMEW/GC5_vs_GC3".

On the main panel of the |Cylc| GUI (on the right hand side of the page)
we will notice various tasks starting, running and finishing.

We can tell that the whole workflow is complete once a "stop" square replaces the triangle.
We will also notice that the text "CMEW/GC5_vs_GC3" turns grey rather than black at this time.

.. admonition:: Troubleshooting
   :class: important

   If any of the tasks fail then the workflow will not complete.

   Refer to CMEW's :doc:`troubleshooting page
   </reference_materials/troubleshooting>` for help.
