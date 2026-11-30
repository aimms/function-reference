.. _.cutoff:

.cutoff
=======

.. meta::
   :description: The suffix .cutoff can be specified when solving mixed integer programs. See its datatype, dimension and how to use it in your model.
   :keywords: cutoff, suffix, Mathematical Program Suffices, Suffices, function reference

Definition
----------

    The ``.cutoff`` suffix can be specified when solving mixed integer
    programs. When specified it overrides the option ``cutoff``.

Datatype
--------

    The value of the ``.cutoff`` suffix is numeric.

.. note::

    -  The suffix ``.cutoff`` is initialized to ``NA``. AIMMS considers it
       specified when its value is not equal to ``NA``.
