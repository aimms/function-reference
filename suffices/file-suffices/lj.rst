.. _.lj:

.lj
===

.. meta::
   :description: The file suffix .lj controls the justification of elements when you write them to a file. See its datatype, dimension and how to use it in your model.
   :keywords: lj, suffix, File Suffices, Suffices, function reference

Definition
----------

    The ``.lj`` suffix controls the element justification. When specified it
    overrides the option ``put_element_justification``.

Datatype
--------

    The value of the ``.lj`` suffix is integer in the range {1..3} and the
    default is ``-1``. The possible values are:

    1
       Right

    2
       Left

    3
       Center

.. note::

    -  The suffix ``.lj`` is initialized to ``-1``. AIMMS considers it
       specified when its value is not equal to ``-1``.

    -  The suffix ``.lj`` is a legacy from GAMS and AIMMS 2.
