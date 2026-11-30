.. aimms:function:: ProfilerPause()

.. _ProfilerPause:

ProfilerPause
=============

.. meta::
   :description: The procedure ProfilerPause temporarily disables measuring the execution time of statements and definitions. Part of the aimms Function Reference.
   :keywords: ProfilerPause, aimms function, Profiler and Debugger, Development Support, function reference

The procedure :aimms:func:`ProfilerPause` temporarily disables measuring the
execution time of statements and definitions.

.. code-block:: aimms

    ProfilerPause 

.. note::

    -  This procedure is the programmatic counterpart of the **Profiler** -
       **Pause** menu command.

    -  This procedure only has effect when the profiler has been activated.

.. seealso::

    The procedure :aimms:func:`ProfilerContinue` and :aimms:func:`ProfilerRestart`.
