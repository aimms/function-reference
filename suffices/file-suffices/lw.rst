.. _.lw:

.lw
===

.. meta::
   :description: The file suffix .lw controls the field width of elements when you write them to a file. See its datatype, dimension and how to use it in your model.
   :keywords: lw, suffix, File Suffices, Suffices, function reference

Definition
----------

    The ``.lw`` suffix controls the element field width. When specified it
    overrides the option ``put_element_width``.

Datatype
--------

    The value of the ``.lw`` suffix is an integer in the range
    {0..``option listing_page_width``} and the default is -1.

.. note::

    -  The suffix ``.lw`` is initialized to ``-1``. AIMMS considers it
       specified when its value is not equal to ``-1``.

    -  The suffix ``.lw`` is a legacy from GAMS and AIMMS 2.
