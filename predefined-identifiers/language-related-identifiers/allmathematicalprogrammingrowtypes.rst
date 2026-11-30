.. aimms:set:: AllMathematicalProgrammingRowTypes

.. _AllMathematicalProgrammingRowTypes:

AllMathematicalProgrammingRowTypes
==================================

.. meta::
   :description: The predefined set AllMathematicalProgrammingRowTypes contains the collection of all possible row types available in the GMP library of aimms.
   :keywords: AllMathematicalProgrammingRowTypes, predefined identifier, Language Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllMathematicalProgrammingRowTypes` contains the
collection of all possible row types available in the GMP library of AIMMS.

.. code-block:: aimms

        Set AllMathematicalProgrammingRowTypes {
            Index      :  IndexMathematicalProgrammingRowTypes;
            Definition :  data { '<=', '=', '>=', ranged };
        }

Definition
----------

    The set :aimms:set:`AllMathematicalProgrammingRowTypes` contains the collection
    of all possible row types available in the GMP library of AIMMS.

Updatability
------------

    The contents of the set cannot be modified.

.. note::

    Element parameters into :aimms:set:`AllMathematicalProgrammingRowTypes` can be
    used as the *type* argument of the :aimms:func:`GMP::Row::SetType` function.

.. seealso::

    The function :aimms:func:`GMP::Row::SetType` and the super set :aimms:set:`AllRowTypes`. The GMP library
    is discussed in more detail in :doc:`optimization-modeling-components/implementing-advanced-algorithms-for-mathematical-programs/index` of the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__.
