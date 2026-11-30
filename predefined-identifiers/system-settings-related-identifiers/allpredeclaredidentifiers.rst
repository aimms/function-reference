.. aimms:set:: AllPredeclaredIdentifiers

.. _AllPredeclaredIdentifiers:

AllPredeclaredIdentifiers
=========================

.. meta::
   :description: The predefined set AllPredeclaredIdentifiers contains the names of all predeclared identifiers in aimms. See its definition and how to use it in your model.
   :keywords: AllPredeclaredIdentifiers, predefined identifier, System Settings Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllPredeclaredIdentifiers` contains the names of
all predeclared identifiers in AIMMS.

.. code-block:: aimms

        Set AllPredeclaredIdentifiers {
            SubsetOf   :  AllSymbols;
            Index      :  IndexPredeclaredIdentifiers;
        }

Definition
----------

    The contents of the set :aimms:set:`AllPredeclaredIdentifiers` is the collection
    of all predeclared identifier names.

Updatability
------------

    The contents of the set cannot be modified.

.. seealso::

    The set :aimms:set:`AllSymbols`.
