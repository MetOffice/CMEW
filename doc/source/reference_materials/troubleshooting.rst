.. (C) Crown Copyright 2026, Met Office.
.. The LICENSE.md file contains full licensing details.

Troubleshooting
===============

The ``extract_data`` tasks fail
-------------------------------

1. At the Met Office, this could be due to being logged out of MASS.
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Confirm diagnosis:**
Check the following file for the specified line:

.. list-table::
   :header-rows: 0
   :widths: 20 80

   * - File
     - ``~/cylc-run/CMEW/<run-name>/log/job/1/extract_data_<assessment_area>_<dataset>/runN/job.err``
   * - Line
     - ``select, command-id=<command_id>, (NOT_LOGGED_IN) run 'moo login' to continue.``


**Solution:**
Type ``moo login`` on the command line to be prompted to log in.


The cdds_CMEW workflows fail
----------------------------

1. At the Met Office, this could be due to being logged out of MASS.
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Confirm diagnosis:**
The ``run_extract_<stream>`` tasks will have failed, with the following file containing the specified line:

.. list-table::
   :header-rows: 0
   :widths: 20 80

   * - File
     - ``~/cylc-run/cdds_CMEW/<run-name>_<dataset>/log/job/<start_year>0101T0000Z/run_extract_<stream>/NN/job.out``
   * - Line
     - ``test, command-id=<command_id>, (NOT_LOGGED_IN) run 'moo login' to continue.``


**Solution:**
Type ``moo login`` on the command line to be prompted to log in.


2. This could be due to the task not being allocated enough time.
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Confirm diagnosis:**
One or more of the ``run_cdds_<dataset>`` tasks will have failed, with the following file containing the specified line:

.. list-table::
   :header-rows: 0
   :widths: 20 80

   * - File
     - ``~/cylc-run/CMEW/<run-name>/log/job/1/run_cdds_<dataset>/NN/job.err``
   * - Line
     - ``error: *** JOB <job_number> ON <CPU_ID> CANCELLED AT <date>T<time> DUE TO TIME LIMIT ***``


**Solution:**
Increase the time given for ``execution time limit`` under the heading ``[[run_cdds<dataset>]]``
in the file ``CMEW/site/<site>.cylc``.
