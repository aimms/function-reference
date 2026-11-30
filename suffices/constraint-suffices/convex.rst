.. _.Convex:

.Convex
=======

.. meta::
   :description: The constraint suffix .Convex is an indicator to the solver Baron that this constraint is convex. See its datatype, dimension and how to use it in your model.
   :keywords: Convex, suffix, Constraint Suffices, Suffices, function reference

Definition
----------

    The constraint suffix ``.Convex`` is an indicator to the solver
    ``Baron`` that this constraint is convex.

Datatype
--------

    The value of the ``.Convex`` suffix is an integer in the range {0,1} and
    the default is 0.

Dimension
---------

    The ``.Convex`` suffix has the same dimension and domain as that of the
    constraint at hand.

.. note::

    -  See also :ref:`sec:var.constr.glob-suff` of the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__.
