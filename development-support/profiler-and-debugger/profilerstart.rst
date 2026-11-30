.. aimms:function:: ProfilerStart()

.. _ProfilerStart:

ProfilerStart
=============

.. meta::
   :description: The procedure ProfilerStart starts measuring the execution time of statements and definitions. See its syntax, arguments, return value and an example.
   :keywords: ProfilerStart, aimms function, Profiler and Debugger, Development Support, function reference

The procedure :aimms:func:`ProfilerStart` starts measuring the execution time of
statements and definitions.

.. code-block:: aimms

    ProfilerStart 

.. note::

    When the option ``profiler_store_data`` has been set to ``On`` profiling
    information is stored in the predefined identifier ``ProfilerData``.

.. seealso::

    The procedures :aimms:func:`ProfilerPause`, :aimms:func:`ProfilerContinue` and :aimms:func:`ProfilerRestart` and the predefined
    identifier :aimms:set:`ProfilerData`.
