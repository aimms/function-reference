.. aimms:procedure:: GMP::Instance::MemoryStatistics(gmpSet, OutputFileName, AppendMode, MarkerText, ShowLeaksOnly, ShowTotals, ShowSinceLastDump, ShowMemPeak, ShowSmallBlockUsage, doAggregate)

.. _GMP::Instance::MemoryStatistics:

GMP::Instance::MemoryStatistics
===============================

.. meta::
   :description: The procedure GMP::Instance::MemoryStatistics writes a report with the memory manager statistics of one or more generated mathematical programs.
   :keywords: GMP::Instance::MemoryStatistics, GMP::Instance, MemoryStatistics, aimms procedure, GMP::Instance Procedures and Functions, The GMP Library, Algorithmic Capabilities, function reference

With the procedure :aimms:func:`GMP::Instance::MemoryStatistics` you can obtain a
report containing the statistics collected by AIMMS' memory manager for
a single or multiple generated mathemetical programs.

.. code-block:: aimms

    GMP::Instance::MemoryStatistics(
         gmpSet,              ! (input) a set of generated mathematical programs
         OutputFileName,      ! (input) scalar string expression
         AppendMode,          ! (optional, default 0) scalar numerical expression
         MarkerText,          ! (optional) scalar string expression
         ShowLeaksOnly,       ! (optional) scalar expression
         ShowTotals,          ! (optional) scalar expression
         ShowSinceLastDump,   ! (optional) scalar expression
         ShowMemPeak,         ! (optional) scalar expression
         ShowSmallBlockUsage, ! (optional) scalar expression
         doAggregate          ! (optional, default 0) scalar expression
         )

Arguments
---------

    *gmpSet*
        A subset of :aimms:set:`AllGeneratedMathematicalPrograms` with generated mathematical programs whose memory
        statistics are to be reported.

    *OutputFileName*
        A string expression holding the name of the file to which the statistics
        must be written.

    *AppendMode*
        An 0-1 value indicating whether the file must be overwritten or whether
        the statistics must be appended to an existing file.

    *MarkerText*
        A string printed at the top of the memory statistics report.

    *ShowLeaksOnly*
        A 0-1 value that is only used internally by AIMMS. The value specified
        doesn't influence the memory statistics report.

    *ShowTotals*
        A 0-1 value indicating whether the report should include detailed
        information about the total memory use in AIMMS' own memory management
        system until the moment of calling :aimms:func:`GMP::Instance::MemoryStatistics`.

    *ShowSinceLastDump*
        A 0-1 value indicating whether the report should include basic and
        detailed information about the memory use in AIMMS' own memory
        management system since the previous call to
        ``GMP:Instance::MemoryStatistics``.

    *ShowMemPeak*
        A 0-1 value indicating whether the report should include detailed
        information about the memory use in AIMMS' own memory management system,
        when the memory consumption was at its peak level prior to calling
        :aimms:func:`GMP::Instance::MemoryStatistics`.

    *ShowSmallBlockUsage*
        A 0-1 value indicating whether the detailed information about the
        ``MemoryStatistics`` memory use in AIMMS' own memory management system
        is included at all in the memory statistics report. Setting this value
        to 0 results in a report with only the most basic statistical
        information about the memory use.

    *doAggregate*
        A 0-1 value (default 0) indicating whether a single aggregated report is
        to be presented or multiple individual reports.

Return Value
------------

    The procedure returns 1 on success, or 0 otherwise.

.. note::

    -  The procedure prints a report of the statistics collected by AIMMS'
       memory manager since the last call to
       :aimms:func:`GMP::Instance::MemoryStatistics`.

    -  AIMMS will only collect memory statistics if the option
       ``memory_statistics`` is ``on``.
