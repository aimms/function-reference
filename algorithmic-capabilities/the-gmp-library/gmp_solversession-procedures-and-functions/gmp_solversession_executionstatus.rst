.. aimms:function:: GMP::SolverSession::ExecutionStatus(solverSession)

.. _GMP::SolverSession::ExecutionStatus:

GMP::SolverSession::ExecutionStatus
===================================

.. meta::
   :description: The function GMP::SolverSession::ExecutionStatus returns the execution status of a solver session. See its syntax, arguments, return value and an example.
   :keywords: GMP::SolverSession::ExecutionStatus, GMP::SolverSession, ExecutionStatus, aimms function, GMP::SolverSession Procedures and Functions, The GMP Library, Algorithmic Capabilities, function reference

The function :aimms:func:`GMP::SolverSession::ExecutionStatus` returns the
execution status of a solver session.

.. code-block:: aimms

    GMP::SolverSession::ExecutionStatus(
         solverSession     ! (input) a solver session
         )

Arguments
---------

    *solverSession*
        An element in the set :aimms:set:`AllSolverSessions`.

Return Value
------------

    An element in the set :aimms:set:`AllExecutionStatuses`. This set contains the following
    elements:

    -  NotStarted,

    -  Pending,

    -  Running,

    -  Interrupted,

    -  Finished.

.. seealso::

    - :aimms:func:`GMP::SolverSession::AsynchronousExecute`.
    - :aimms:func:`GMP::SolverSession::Interrupt`.
    - :aimms:func:`GMP::SolverSession::WaitForCompletion`.
    - :aimms:func:`GMP::SolverSession::WaitForSingleCompletion`.
