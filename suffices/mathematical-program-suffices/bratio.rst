.. _.bratio:

.bratio
=======

.. meta::
   :description: The mathematical program suffix .bratio controls the basis acceptance test when a solve starts from an advanced basis. See its datatype and how to use it.
   :keywords: bratio, suffix, Mathematical Program Suffices, Suffices, function reference

Definition
----------

    The ``.bratio`` suffix controls the basis acceptance test. When
    specified it overrides the option ``accept_basis``.

Datatype
--------

    The value of the ``.bratio`` suffix is numeric.

.. note::

    -  The suffix ``.bratio`` is initialized to ``NA``. AIMMS considers it
       specified when its value is not equal to ``NA``.
