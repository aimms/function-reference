.. aimms:set:: AllFiles

.. _AllFiles:

AllFiles
========

.. meta::
   :description: The predefined set AllFiles contains the names of all files declared within an aimms model. See its definition and how to use it in your model.
   :keywords: AllFiles, predefined identifier, Model Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllFiles` contains the names of all files declared
within an AIMMS model.

.. code-block:: aimms

        Set AllFiles {
            SubsetOf   :  AllIdentifiers;
            Index      :  IndexFiles;
        }

Definition
----------

    The contents of the set :aimms:set:`AllFiles` is the collection of all file
    identifiers defined within a particular model.

Updatability
------------

    The contents of the set can only be modified by adding or deleting file
    identifiers in the **Model Explorer**.

.. note::

    The set :aimms:set:`AllFiles` is the range of the element parameter :aimms:set:`CurrentFile`.

.. seealso::

    The element parameter :aimms:set:`CurrentFile`. Files are discussed in :doc:`data-communication-components/text-reports-and-output-listing/the-file-declaration` of
    the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__.
