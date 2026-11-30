.. _.nj:

.nj
===

.. meta::
   :description: The file suffix .nj controls the justification of numbers when you write them to a file. See its datatype, dimension and how to use it in your model.
   :keywords: nj, suffix, File Suffices, Suffices, function reference

Definition
----------

    The ``.nj`` suffix controls numeric justification. When specified it
    overrides the option ``put_number_justification``.

Datatype
--------

    The value of the ``.nj`` suffix is integer in the range {1..3} and the
    default is ``-1``. The possible values are:

    1
       Right

    2
       Left

    3
       Center

.. note::

    -  The suffix ``.nj`` is initialized to ``-1``. AIMMS considers it
       specified when its value is not equal to ``-1``.

    -  The suffix ``.nj`` is a legacy from GAMS and AIMMS 2.
