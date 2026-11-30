.. _.reslim:

.reslim
=======

.. meta::
   :description: When specified, the solution process stops after .reslim seconds. See its datatype, dimension and how to use it in your model.
   :keywords: reslim, suffix, Mathematical Program Suffices, Suffices, function reference

Definition
----------

    When specified, the solution process stops after ``.reslim`` seconds.
    When specified it overrides the option ``time_limit``.

Datatype
--------

    The value of the ``.reslim`` suffix is numeric.

.. note::

    -  The suffix ``.optcr`` is initialized to ``NA``. AIMMS considers it
       specified when its value is not equal to ``NA``.
