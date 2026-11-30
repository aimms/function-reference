.. _.nodlim:

.nodlim
=======

.. meta::
   :description: The .nodlim controls the maximum number of nodes created during the Branch and Bound process. See its datatype, dimension and how to use it in your model.
   :keywords: nodlim, suffix, Mathematical Program Suffices, Suffices, function reference

Definition
----------

    The ``.nodlim`` controls the maximum number of nodes created during the
    Branch and Bound process. When specified it overrides the option
    ``maximal_number_of_nodes``.

Datatype
--------

    The value of the ``.nodlim`` suffix is numeric.

.. note::

    -  The suffix ``.nodlim`` is initialized to ``NA``. AIMMS considers it
       specified when its value is not equal to ``NA``.
