.. aimms:procedure:: DataManagerFileGetCurrent(filename)

.. _DataManagerFileGetCurrent:

DataManagerFileGetCurrent
=========================

.. meta::
   :description: With the procedure DataManagerFileGetCurrent you can obtain the name of the current data file. See its syntax, arguments, return value and an example.
   :keywords: DataManagerFileGetCurrent, aimms procedure, Data Manager Files, Data Management via a Single Data Manager File, Deprecated, function reference

With the procedure :aimms:func:`DataManagerFileGetCurrent` you can obtain the name
of the current data file.

.. code-block:: aimms

    DataManagerFileGetCurrent(
            filename          ! (output) a scalar string
            )

Arguments
---------

    *filename*
        A string to contain the name of the current data file (relative to the
        project directory).

Return Value
------------

    The procedure returns 1 on success, or 0 otherwise.

.. note::

    -  This function is only applicable if the project option
       ``Data_Management_style`` is set to ``Single_Data_Manager_file``.

.. seealso::

    The procedures :aimms:func:`DataManagerFileNew`, :aimms:func:`DataManagerFileOpen`.
