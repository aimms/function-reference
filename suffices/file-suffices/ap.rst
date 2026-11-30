.. _.Ap:

.Ap
===

.. meta::
   :description: The file suffix .Ap controls whether output is appended to an existing file or overwrites it. See its datatype, dimension and how to use it in your model.
   :keywords: Ap, suffix, File Suffices, Suffices, function reference

Definition
----------

    The ``.Ap`` suffix controls the append mode of the file.

Datatype
--------

    The value of the ``.Ap`` suffix is an integer in the range {0,1} and the
    default is 0. The interpretation of the possible values is:

    0
       Overwrite

    1
       Append

.. note::

    -  The file attribute *mode* should be used instead.
