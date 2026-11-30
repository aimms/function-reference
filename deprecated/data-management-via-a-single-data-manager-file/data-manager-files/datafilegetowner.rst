.. aimms:procedure:: DataFileGetOwner(datafile, owner)

.. _DataFileGetOwner:

DataFileGetOwner
================

.. meta::
   :description: With the procedure DataFileGetOwner you can obtain the name of the user that currently owns a specific case or dataset. Part of the aimms Function Reference.
   :keywords: DataFileGetOwner, aimms procedure, Data Manager Files, Data Management via a Single Data Manager File, Deprecated, function reference

With the procedure :aimms:func:`DataFileGetOwner` you can obtain the name of the
user that currently owns a specific case or dataset.

.. code-block:: aimms

    DataFileGetOwner(
            datafile,      ! (input) element in the set AllDataFiles
            owner          ! (output) scalar string parameter
            )

Arguments
---------

    *datafile*
        An element in the set :aimms:set:`AllDataFiles`.

    *owner*
        A scalar string valued parameter. On return this parameter will contain
        the name of the user that owns the datafile. If there is no current
        owner, or if the project does not have a user database associated with
        it, then an empty string is returned.

Return Value
------------

    The procedure returns 1 if the given datafile exists, and 0 otherwise.

.. note::

    -  This function is only applicable if the project option
       ``Data_Management_style`` is set to ``Single_Data_Manager_file``.

.. seealso::

    The procedures :aimms:func:`DataFileExists`, :aimms:func:`DataFileGetGroup`.
