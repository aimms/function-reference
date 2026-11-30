.. aimms:set:: AllIndices

.. _AllIndices:

AllIndices
==========

.. meta::
   :description: The predefined set AllIndices contains the names of all indices defined within an aimms model. See its definition and how to use it in your model.
   :keywords: AllIndices, predefined identifier, Model Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllIndices` contains the names of all indices
defined within an AIMMS model.

.. code-block:: aimms

        Set AllIndices {
            SubsetOf   :  AllIdentifiers;
            Index      :  IndexIndices;
        }

Definition
----------

    The contents of the set :aimms:set:`AllIndices` is the collection of all indices
    defined within a particular model.

Updatability
------------

    The contents of the set can only be modified by adding indices to or
    deleting indices from sets within the **Model Explorer**.

.. seealso::

    The sets :aimms:set:`AllSets`, :aimms:set:`AllIdentifiers`. Sets and their corresponding indices are
    discussed in :doc:`non-procedural-language-components/set-declaration/set-declaration-and-attributes` of the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__.
