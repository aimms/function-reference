.. aimms:function:: GMP::Column::GetName(GMP, column)

.. _GMP::Column::GetName:

GMP::Column::GetName
====================

.. meta::
   :description: The function GMP::Column::GetName returns the name of a column in the matrix of a generated mathematical program. Part of the aimms Function Reference.
   :keywords: GMP::Column::GetName, GMP::Column, GetName, aimms function, GMP::Column Procedures and Functions, The GMP Library, Algorithmic Capabilities, function reference

The function :aimms:func:`GMP::Column::GetName` returns the name of a column in
the matrix of a generated mathematical program.

.. code-block:: aimms

    GMP::Column::GetName(
         GMP,            ! (input) a generated mathematical program
         column          ! (input) a scalar reference or column number
         )

Arguments
---------

    *GMP*
        An element in :aimms:set:`AllGeneratedMathematicalPrograms`.

    *column*
        A scalar reference to an existing column in the matrix or an element in the
        set :aimms:set:`Integers` in the range :math:`\{ 0 .. n-1 \}` where :math:`n` is the
        number of columns in the matrix.

Return Value
------------

    The function returns a string.

.. seealso::

    - The routines :aimms:func:`GMP::Instance::Generate` and :aimms:func:`GMP::row::GetName`.
