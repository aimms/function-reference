.. aimms:set:: AllMathematicalPrograms

.. _AllMathematicalPrograms:

AllMathematicalPrograms
=======================

.. meta::
   :description: The predefined set AllMathematicalprograms contains the names of all mathematical programs within an aimms model. Part of the aimms Function Reference.
   :keywords: AllMathematicalPrograms, predefined identifier, Model Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllMathematicalprograms` contains the names of all
mathematical programs within an AIMMS model.

.. code-block:: aimms

        Set AllMathematicalPrograms {
            SubsetOf   :  AllIdentifiers;
            Index      :  IndexMathematicalPrograms;
        }

Definition
----------

    The contents of the set :aimms:set:`AllMathematicalPrograms` is the collection of
    all *symbolic* mathematical programs defined within a particular model.

Updatability
------------

    The contents of the set can only be modified by adding or deleting
    mathematical in the **Model Explorer**.

.. seealso::

    -  Mathematical programs in :doc:`optimization-modeling-components/solving-mathematical-programs/mathematicalprogram-declaration-and-attributes` of the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__.

    -  The functions :aimms:func:`GMP::Instance::Generate`, :aimms:func:`GMP::Instance::GenerateStochasticProgram`, and :aimms:func:`GMP::Instance::GetSymbolicMathematicalProgram`.
