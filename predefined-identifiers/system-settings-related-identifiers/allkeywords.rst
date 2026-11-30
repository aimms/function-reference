.. aimms:set:: AllKeywords

.. _AllKeywords:

AllKeywords
===========

.. meta::
   :description: The predefined set AllKeywords contains the names of all keywords in aimms. See its definition and how to use it in your model.
   :keywords: AllKeywords, predefined identifier, System Settings Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllKeywords` contains the names of all keywords in
AIMMS.

.. code-block:: aimms

        Set AllKeywords {
            SubsetOf   :  AllSymbols;
            Index      :  IndexKeywords;
        }

Definition
----------

    The contents of the set :aimms:set:`AllKeywords` is the collection of all
    keywords.

Updatability
------------

    The contents of the set cannot be modified.

.. seealso::

    The set :aimms:set:`AllSymbols`.
