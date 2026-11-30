.. aimms:set:: AllConstraintProgrammingRowTypes

.. _AllConstraintProgrammingRowTypes:

AllConstraintProgrammingRowTypes
================================

.. meta::
   :description: The predefined set AllConstraintProgrammingRowTypes contains the row types available in the constraint programming global constraint cp::Count.
   :keywords: AllConstraintProgrammingRowTypes, predefined identifier, Language Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllConstraintProgrammingRowTypes` contains the
collection of all possible row types available to be used by the
Constraint Programming global constraint :aimms:func:`cp::Count`.

.. code-block:: aimms

        Set AllConstraintProgrammingRowTypes {
            SubsetOf   :  AllRowTypes;
            Index      :  IndexConstraintProgrammingRowTypes;
            Definition :  data { '<=', '=', '>=', '<', '>', '<>' };
        }

Definition
----------

    The set :aimms:set:`AllConstraintProgrammingRowTypes` contains the collection of
    all possible row types available as relation operator to the function
    :aimms:func:`cp::Count`.

Updatability
------------

    The contents of the set cannot be modified.

.. seealso::

    The function :aimms:func:`cp::Count` and the set :aimms:set:`AllRowTypes`
