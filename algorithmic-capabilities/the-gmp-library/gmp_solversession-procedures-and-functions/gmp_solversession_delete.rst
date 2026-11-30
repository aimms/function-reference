.. aimms:procedure:: GMP::SolverSession::Delete(solverSession)

.. _GMP::SolverSession::Delete:

GMP::SolverSession::Delete
==========================

.. meta::
   :description: The procedure GMP::SolverSession::Delete deletes the specified solver session. See its syntax, arguments, return value and an example.
   :keywords: GMP::SolverSession::Delete, GMP::SolverSession, Delete, aimms procedure, GMP::SolverSession Procedures and Functions, The GMP Library, Algorithmic Capabilities, function reference

The procedure :aimms:func:`GMP::SolverSession::Delete` deletes the
specified solver session.

.. code-block:: aimms

    GMP::SolverSession::Delete(
         solverSession   ! (input) a solver session
         )

Arguments
---------

    *solverSession*
        An element in the set :aimms:set:`AllSolverSessions`.

Return Value
------------

    The procedure returns 1 on success, or 0 otherwise.

.. note::

    This procedure was added in AIMMS version 25.7, and replaces the deprecated procedure ``GMP::Instance::DeleteSolverSession``.

.. seealso::

    - The functions :aimms:func:`GMP::Instance::CreateSolverSession` and :aimms:func:`GMP::SolverSession::GetInstance`.
