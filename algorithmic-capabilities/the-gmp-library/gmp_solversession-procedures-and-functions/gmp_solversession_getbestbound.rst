.. aimms:function:: GMP::SolverSession::GetBestBound(solverSession)

.. _GMP::SolverSession::GetBestBound:

GMP::SolverSession::GetBestBound
================================

.. meta::
   :description: The function GMP::SolverSession::GetBestBound returns the best known bound for a solver session. See its syntax, arguments, return value and an example.
   :keywords: GMP::SolverSession::GetBestBound, GMP::SolverSession, GetBestBound, aimms function, GMP::SolverSession Procedures and Functions, The GMP Library, Algorithmic Capabilities, function reference

The function :aimms:func:`GMP::SolverSession::GetBestBound` returns the best known
bound for a solver session.

.. code-block:: aimms

    GMP::SolverSession::GetBestBound(
         solverSession     ! (input) a solver session
         )

Arguments
---------

    *solverSession*
        An element in the set :aimms:set:`AllSolverSessions`.

Return Value
------------

    In case of success, the best known bound. Otherwise it returns ``UNDF``.

.. note::

    -  This function can be used for GMPs with model type MIP, MIQP or MIQCP.

    -  This function can also be used for GMPs solved with BARON,
       regardless of the model type.

    -  This function can also be used for GMPs with model type QP that are
       solved with CPLEX, if the CPLEX option *Solution Target* is set to
       'Search for global optimum'.

    -  This function can also be used for GMPs with model type QP, QCP, NLP or MINLP
       that are solved with GUROBI.

    -  For multi-objective models, the best bound refers to the (blended) objective
       with the highest priority.

.. seealso::

    - :aimms:func:`GMP::SolverSession::Execute`.
    - :aimms:func:`GMP::SolverSession::GetObjective`.
    - :aimms:func:`GMP::SolverSession::GetIterationsUsed`.
    - :aimms:func:`GMP::SolverSession::GetMemoryUsed`.
    - :aimms:func:`GMP::SolverSession::GetTimeUsed`.
