.. aimms:set:: AllStochasticScenarios

.. _AllStochasticScenarios:

AllStochasticScenarios
======================

.. meta::
   :description: The predefined set AllStochasticScenarios contains the names of all stochastic scenarios. See its definition and how to use it in your model.
   :keywords: AllStochasticScenarios, predefined identifier, Execution State Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllStochasticScenarios` contains the names of all
stochastic scenarios.

.. code-block:: aimms

        Set AllStochasticScenarios {
            Index       :  IndexStochasticScenarios;
        }

Definition
----------

    The contents of the set :aimms:set:`AllStochasticScenarios` is the collection of
    all stochastic scenarios.

Updatability
------------

    The contents of the set can be modified in the model.

.. seealso::

    -  Stochastic programming is discussed in :doc:`optimization-modeling-components/stochastic-programming/index` of the Language
       Reference.

    -  The intrinsic function :aimms:func:`GMP::Instance::GenerateStochasticProgram`.
