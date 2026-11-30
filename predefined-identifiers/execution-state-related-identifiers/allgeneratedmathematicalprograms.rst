.. aimms:set:: AllGeneratedMathematicalPrograms

.. _AllGeneratedMathematicalPrograms:

AllGeneratedMathematicalPrograms
================================

.. meta::
   :description: The predefined set AllGeneratedMathematicalPrograms contains the names of all generated mathematical programs of the mathematical programs in a model.
   :keywords: AllGeneratedMathematicalPrograms, predefined identifier, Execution State Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllGeneratedMathematicalPrograms` contains the
names of all generated mathematical programs associated with the
symbolic mathematical programs in an AIMMS model.

.. code-block:: aimms

        Set AllGeneratedMathematicalPrograms {
            Index       :  IndexGeneratedMathematicalPrograms;
            Parameter   :  CurrentGeneratedMathematicalProgram;
        }

Definition
----------

    -  The contents of the set :aimms:set:`AllGeneratedMathematicalPrograms` is the
       collection of all generated mathematical programs associated with
       symbolic mathematical programs in your model, and generated through
       the ``SOLVE`` statement, or the functions :aimms:func:`GMP::Instance::Generate`
       and :aimms:func:`GMP::Instance::CreateDual`.

    -  The element parameter ``CurrentGeneratedMathematicalProgram`` refers
       to the currently active generated mathematical program instance.

Updatability
------------

    The contents of the set can only be modified through the ``SOLVE``
    statement, and the functions :aimms:func:`GMP::Instance::Generate`,
    :aimms:func:`GMP::Instance::Copy`, :aimms:func:`GMP::Instance::Rename`,
    :aimms:func:`GMP::Instance::Delete` and :aimms:func:`GMP::Instance::CreateDual`.

.. seealso::

    The function :aimms:func:`GMP::Instance::Generate`, :aimms:func:`GMP::Instance::Copy`, :aimms:func:`GMP::Instance::Rename`, :aimms:func:`GMP::Instance::Delete` and :aimms:func:`GMP::Instance::CreateDual`.
