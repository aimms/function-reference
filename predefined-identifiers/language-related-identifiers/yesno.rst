.. aimms:set:: YesNo

.. _YesNo:

YesNo
=====

.. meta::
   :description: The predefined set YesNo contains the two elements Yes and No, which you can use as the range of yes or no element parameters in your model.
   :keywords: YesNo, predefined identifier, Language Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`YesNo` defines the set of elements ``Yes`` and
``No``.

.. code-block:: aimms

        Set YesNo {
            SubsetOf   :  AllValueKeywords;
            Index      :  IndexYesNo;
            Definition :  data { yes, no };
        }

Definition
----------

    The predefined set :aimms:set:`YesNo` defines the set of elements ``Yes`` and
    ``No``.

Updatability
------------

    The contents of the set :aimms:set:`YesNo` cannot be modified.

.. note::

    The set :aimms:set:`YesNo` is not used by AIMMS anymore.

.. seealso::

    The set :aimms:set:`AllValueKeywords`.
