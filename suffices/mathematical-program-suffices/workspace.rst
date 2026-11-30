.. _.workspace:

.workspace
==========

.. meta::
   :description: The suffix .workspace controls the amount of workspace to be used by the solver in Mb. See its datatype, dimension and how to use it in your model.
   :keywords: workspace, suffix, Mathematical Program Suffices, Suffices, function reference

Definition
----------

    The ``.workspace`` suffix controls the amount of workspace to be used by
    the solver in Mb. When specified it overrides the option ``workspace``.

Datatype
--------

    The value of the ``.workspace`` suffix is numeric.

.. note::

    -  The suffix ``.workspace`` is initialized to ``NA``. AIMMS considers
       it specified when its value is not equal to ``NA``.
