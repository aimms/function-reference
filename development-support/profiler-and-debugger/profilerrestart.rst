.. aimms:function:: ProfilerRestart()

.. _ProfilerRestart:

ProfilerRestart
===============

.. meta::
   :description: The procedure ProfilerRestart clears the execution time measurement data of all statements and definitions. Part of the aimms Function Reference.
   :keywords: ProfilerRestart, aimms function, Profiler and Debugger, Development Support, function reference

The procedure :aimms:func:`ProfilerRestart` clears the execution time measurement
data of all statements and definitions.

.. code-block:: aimms

    ProfilerRestart 

.. note::

    -  This procedure is the programmatic counterpart of the **Profiler** -
       **Restart** menu command.

    -  This procedure only has effect when the profiler has been activated.

.. seealso::

    The procedure :aimms:func:`ProfilerContinue` and :aimms:func:`ProfilerPause`.
