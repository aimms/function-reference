.. aimms:set:: AllStochasticGenerationModes

.. _AllStochasticGenerationModes:

AllStochasticGenerationModes
============================

.. meta::
   :description: The predefined set AllStochasticGenerationModes contains the modes in which GMP::Instance::GenerateStochasticProgram can generate a stochastic program.
   :keywords: AllStochasticGenerationModes, predefined identifier, Language Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllStochasticGenerationModes` defines the modes in
which :aimms:func:`GMP::Instance::GenerateStochasticProgram` may generate a stochastic programming problem.

.. code-block:: aimms

        Set AllStochasticGenerationModes {
            Index      :  IndexStochasticGenerationModes;
            Definition :  {
                data { CreateNonAnticipativityConstraints,
                       SubstituteStochasticVariables }
            }
        }

Definition
----------

    The predefined set :aimms:set:`AllStochasticGenerationModes` defines the set of
    elements ``CreateNonAnticipativityConstraints`` and
    ``SubstituteStochasticVariables``.

Updatability
------------

    The contents of the set :aimms:set:`AllStochasticGenerationModes` cannot be
    modified.

.. seealso::

    -  Stochastic programming is discussed in :doc:`optimization-modeling-components/stochastic-programming/index` of the Language
       Reference.

    -  The intrinsic function :aimms:func:`GMP::Instance::GenerateStochasticProgram`.
