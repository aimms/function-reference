.. aimms:set:: CurrentCaseSelection

.. _CurrentCaseSelection:

CurrentCaseSelection
====================

.. meta::
   :description: The predefined set CurrentCaseSelection contains the current multiple case selection within an aimms project. Part of the aimms Function Reference.
   :keywords: CurrentCaseSelection, predefined identifier, Case Management Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`CurrentCaseSelection` contains the current
multiple case selection within an AIMMS project.

.. code-block:: aimms

        Set CurrentCaseSelection {
            SubsetOf   :  AllCases;
            Index      :  IndexCurrentCaseSelection;
        }

Definition
----------

    The contents of the set :aimms:set:`CurrentCaseSelection` is the collection of
    (integer) case references (as elements of :aimms:set:`AllCases`) that is currently
    part of the multiple case selection.

Updatability
------------

    The contents of the set can be modified through the **Data-Multiple
    Cases** menu, by calling the function :aimms:func:`CaseSelectMultiple`, or programmatically
    through a direct assignment within the model.

.. seealso::

    The set :aimms:set:`AllCases`. Working with multiple cases is discussed in full
    detail in :doc:`data-management/case-management/managing-multiple-case-selections`.
