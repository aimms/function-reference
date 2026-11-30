.. aimms:set:: AllRowTypes

.. _AllRowTypes:

AllRowTypes
===========

.. meta::
   :description: The predefined set AllRowTypes contains the collection of all possible row types and is the superset of . See its definition and how to use it in your model.
   :keywords: AllRowTypes, predefined identifier, Language Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllRowTypes` contains the collection of all
possible row types and is the superset of .

.. code-block:: aimms

        Set AllRowTypes {
            Index      :  IndexRowTypes;
            Definition :  data { '<=', '=', '>=', ranged, '<', '>', '<>' };
        }

Definition
----------

    The set :aimms:set:`AllRowTypes` contains the collection of all possible row
    types available in AIMMS.

Updatability
------------

    The contents of the set cannot be modified.

.. note::

    Element parameters into :aimms:set:`AllRowTypes` can be used as the *type*
    argument of the :aimms:func:`GMP::Row::SetType` function.

.. seealso::

    The function :aimms:func:`GMP::Row::SetType`. The GMP library is discussed in more detail
    in :doc:`optimization-modeling-components/implementing-advanced-algorithms-for-mathematical-programs/index` of the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__.
