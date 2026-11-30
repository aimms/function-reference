.. _.Level:

.Level
======

.. meta::
   :description: The suffix .Level contains the current value of a variable. See its datatype, dimension and how to use it in your model.
   :keywords: Level, suffix, Variable and Constraint Suffices, Suffices, function reference

Definition
----------

    The ``.Level`` suffix contains the current value of a variable. When the
    property ``Level`` of a constraint is set, the ``.Level`` suffix
    contains the current value of the left hand side of the constraint after
    the last solve.

Datatype
--------

    The value of the ``.Level`` suffix is numeric.

Dimension
---------

    The ``.Level`` suffix has the same dimension and domain as that of the
    constraint or variable at hand.

.. note::

    -  When a variable without a suffix is used inside an assignment
       statement or a parameter definition the ``.Level`` suffix is
       automatically used.

    -  See also :ref:`sec:constr.values` of the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__.

    -  The GAMS and AIMMS 2 equivalent suffix name is ``.l``.
