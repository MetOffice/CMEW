.. (C) Crown Copyright 2026, Met Office.
.. The LICENSE.md file contains full licensing details.

Overview and prerequisites
--------------------------

.. admonition:: Overview
   :class: note

   .. grid:: 1
      :gutter: 3
      :margin: 4 3 0 5

      .. grid-item-card:: Learning

         In this tutorial,
         we will put a copy of the |CMEW| workflow onto our local machine
         and run the radiation budget and monsoon areas,
         using the model development runs **u-cw673** and **u-bv546**.

         We will use the command line to run commands,
         some of these commands will open the Rose GUI and our internet browser.

      .. grid-item-card:: Prerequisites

         a) SSH access to GitHub.
         b) Access to MASS. Type ``moo login`` to confirm you are logged in.
         c) Appropriate ``.bash_profile`` and ``.bashrc`` set-ups `for running Cylc workflows <https://cylc.github.io/cylc-doc/stable/html/user-guide/troubleshooting.html#shell-login-profile-files>`__.
         d) No previous runs of |CMEW| in ``cylc-run``.

         .. dropdown:: What if I do have previous runs of CMEW?

            We are going to use a named run of |CMEW| in this tutorial.
            |Cylc| will not allow a mixture of named and numbered runs of the same workflow.
            |Cylc| will also not allow the same workflow to be run from different locations,
            and this tutorial installs |CMEW| into a new directory.

            If the above apply,
            then in order to follow the steps in this tutorial,
            you will have to clean all previous runs of |CMEW|.

            To do this, clean all workflow containing "CMEW" with the command::

               cylc clean '*CMEW*'


      .. grid-item-card:: Timings

         We expect this tutorial to take around 45 minutes.

      .. grid-item-card:: Format

         Instructions are in boxes like this:

         .. admonition:: This is something to *do*
            :class: admonition-todo

            These may be commands to type or descriptions of buttons to click.
