.. aimms:set:: AllIntrinsics

.. _AllIntrinsics:

AllIntrinsics
=============

.. meta::
   :description: The predefined set AllIntrinsics contains the names of all standard aimms functions and operators. See its definition and how to use it in your model.
   :keywords: AllIntrinsics, predefined identifier, System Settings Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllIntrinsics` contains the names of all standard
AIMMS functions and operators.

.. code-block:: aimms

        Set AllIntrinsics {
            SubsetOf   :  AllSymbols;
            Index      :  IndexIntrinsics;
        }

Definition
----------

    The contents of the set :aimms:set:`AllIntrinsics` is the collection of all
    standard functions and operators.

Updatability
------------

    The contents of the set cannot be modified.

.. seealso::

    The set :aimms:set:`AllSymbols`.
