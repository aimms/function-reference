.. aimms:procedure:: GMP::Instance::DeleteSolverSession(solverSession)

.. _GMP::Instance::DeleteSolverSession:

GMP::Instance::DeleteSolverSession
==================================

.. meta::
   :description: The procedure GMP::Instance::DeleteSolverSession deletes the specified solver session. See its syntax, arguments, return value and an example.
   :keywords: GMP::Instance::DeleteSolverSession, GMP::Instance, DeleteSolverSession, aimms procedure, GMP::Instance Procedures and Functions, The GMP Library, Algorithmic Capabilities, function reference

The procedure :aimms:func:`GMP::Instance::DeleteSolverSession` deletes the
specified solver session.

.. code-block:: aimms

    GMP::Instance::DeleteSolverSession(
         solverSession      ! (input) a solver session
         )

Arguments
---------

    *solverSession*
        An element in the set :aimms:set:`AllSolverSessions`.

Return Value
------------

    The procedure returns 1 on success, or 0 otherwise.

.. note::

    This procedure has been deprecated since AIMMS version 25.7. It has been replaced by the procedure :aimms:func:`GMP::SolverSession::Delete`.

.. seealso::

    - The functions :aimms:func:`GMP::Instance::CreateSolverSession` and :aimms:func:`GMP::SolverSession::Delete`.
