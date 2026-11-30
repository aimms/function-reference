.. aimms:set:: AllGMPExtensions

.. _AllGMPExtensions:

AllGMPExtensions
================

.. meta::
   :description: The predefined set AllGMPExtensions contains the collection of all possible extensions in the GMP library of aimms. Part of the aimms Function Reference.
   :keywords: AllGMPExtensions, predefined identifier, Language Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllGMPExtensions` contains the collection of all
possible extensions in the GMP library of AIMMS.

.. code-block:: aimms

        Set AllGMPExtensions {
            Index      :  IndexGMPExtensions;
            Definition :  {
                 data { DualObjective, DualDefinition,
                        DualLowerBound, DualUpperBound }
            }
        }

Definition
----------

    The predefined set :aimms:set:`AllGMPExtensions` contains the collection of all
    possible extensions in the GMP library of AIMMS.

Updatability
------------

    The contents of the set cannot be modified.

.. note::

    Together with the suffixes ``.ExtendedConstraint`` and
    ``.ExtendedVariable``, element parameters into :aimms:set:`AllGMPExtensions` can
    be used as the ``extension`` argument of a constraint, a variable, and a
    mathematical program.

.. seealso::

    The set :aimms:set:`AllSuffixNames`. The GMP library is discussed in more detail in
    :doc:`optimization-modeling-components/implementing-advanced-algorithms-for-mathematical-programs/index` of the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__.
