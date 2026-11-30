.. aimms:procedure:: GMP::Column::Unfreeze(GMP, column)

.. _GMP::Column::Unfreeze:

GMP::Column::Unfreeze
=====================

.. meta::
   :description: The procedure GMP::Column::Unfreeze removes the frozen status of a column in a generated mathematical program. Part of the aimms Function Reference.
   :keywords: GMP::Column::Unfreeze, GMP::Column, Unfreeze, aimms procedure, GMP::Column Procedures and Functions, The GMP Library, Algorithmic Capabilities, function reference

The procedure :aimms:func:`GMP::Column::Unfreeze` removes the frozen status of a
column in a generated mathematical program.

.. code-block:: aimms

    GMP::Column::Unfreeze(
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

    The procedure returns 1 on success, and 0 otherwise.

.. note::

    -  Use :aimms:func:`GMP::Column::UnfreezeMulti` or :aimms:func:`GMP::Column::UnfreezeRaw`
       if many columns have to be unfrozen, because that will be more efficient.

    -  During a call to procedure :aimms:func:`GMP::Column::Freeze` AIMMS stores the
       upper and lower bound of the column before the procedure was called.
       This information is used when procedure :aimms:func:`GMP::Column::Unfreeze` is
       called thereafter. This information is not copied by the function
       :aimms:func:`GMP::Instance::Copy`. Therefore the call to
       :aimms:func:`GMP::Column::Unfreeze` in the following piece of code is useless:

       .. code-block:: aimms

                  GMP::Column::Freeze( gmp1, x1, 20 );
                  gmp2 := GMP::Instance::Copy( gmp1, "cpy" );
                  GMP::Column::Unfreeze( gmp2, x1 );

.. seealso::

    - The routines :aimms:func:`GMP::Instance::Generate`, :aimms:func:`GMP::Column::UnfreezeMulti`, :aimms:func:`GMP::Column::UnfreezeRaw`, :aimms:func:`GMP::Column::Freeze` and :aimms:func:`GMP::Instance::Copy`.
