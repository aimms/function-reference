.. aimms:procedure:: PrintEndReport(None)

.. _PrintEndReport:

PrintEndReport
==============

.. meta::
   :description: The procedure PrintEndReport finishes printing a report that was started with PrintStartReport and sends it to the printer or file.
   :keywords: PrintEndReport, aimms procedure, Page Functions, User Interface Related Functions, function reference

With the procedure ``PageEndReport`` you finish the printing of a report
that was started via a call to :aimms:func:`PrintStartReport`.

.. code-block:: aimms

    PrintEndReport

Arguments
---------

    *None*

Return Value
------------

    The procedure returns 1 on success, or 0, if there was no current
    report.

.. seealso::

    The procedures :aimms:func:`PrintStartReport`, :aimms:func:`PrintPage`.
