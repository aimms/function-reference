.. aimms:set:: AllBasicValues

.. _AllBasicValues:

AllBasicValues
==============

.. meta::
   :description: The predefined set AllBasicValues contains the names of all basic values available in aimms. See its definition and how to use it in your model.
   :keywords: AllBasicValues, predefined identifier, Language Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllBasicValues` contains the names of all basic
values available in AIMMS.

.. code-block:: aimms

        Set AllBasicValues {
            Index      :  IndexBasicValues;
            Definition :  data { NonBasic, Basic, SuperBasic };
        }

Definition
----------

    The set :aimms:set:`AllBasicValues` contains the names of all basic values in
    AIMMS.

Updatability
------------

    The contents of the set cannot be modified.
