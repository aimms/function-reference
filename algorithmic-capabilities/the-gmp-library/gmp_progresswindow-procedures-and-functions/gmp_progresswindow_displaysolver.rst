.. aimms:procedure:: GMP::ProgressWindow::DisplaySolver(name, Category)

.. _GMP::ProgressWindow::DisplaySolver:

GMP::ProgressWindow::DisplaySolver
==================================

.. meta::
   :description: The procedure GMP::ProgressWindow::DisplaySolver writes the solver name to the Progress Window. See its syntax, arguments, return value and an example.
   :keywords: GMP::ProgressWindow::DisplaySolver, GMP::ProgressWindow, DisplaySolver, aimms procedure, GMP::ProgressWindow Procedures and Functions, The GMP Library, Algorithmic Capabilities, function reference

The procedure :aimms:func:`GMP::ProgressWindow::DisplaySolver` writes the solver
name to the Progress Window.

.. code-block:: aimms

    GMP::ProgressWindow::DisplaySolver(
         name,             ! (input) a solver name
         [Category]        ! (optional) a progress category
         )

Arguments
---------

    *name*
        A scalar string representing the solver name.

    *Category*
        An element in the set :aimms:set:`AllProgressCategories`.

Return Value
------------

    The procedure returns 1 on success, or 0 otherwise.

.. note::

    If the *Category* argument is used then the element should be created
    with the function :aimms:func:`GMP::SolverSession::CreateProgressCategory`.

.. seealso::

    - The routines :aimms:func:`GMP::ProgressWindow::DisplaySolverStatus`, :aimms:func:`GMP::ProgressWindow::DisplayProgramStatus`, :aimms:func:`GMP::ProgressWindow::DisplayLine` and :aimms:func:`GMP::SolverSession::CreateProgressCategory`.
