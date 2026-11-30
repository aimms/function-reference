.. aimms:function:: GMP::Linearization::GetLagrangeMultiplier(GMP, row, linNo)

.. _GMP::Linearization::GetLagrangeMultiplier:

GMP::Linearization::GetLagrangeMultiplier
=========================================

.. meta::
   :description: The function GMP::Linearization::GetLagrangeMultiplier returns the Lagrange multiplier used when a linearization row was added to a generated program.
   :keywords: GMP::Linearization::GetLagrangeMultiplier, GMP::Linearization, GetLagrangeMultiplier, aimms function, GMP::Linearization Procedures and Functions, The GMP Library, Algorithmic Capabilities, function reference

The function :aimms:func:`GMP::Linearization::GetLagrangeMultiplier` returns the
Lagrange multiplier used when adding the linearization of a row to a
generated mathematical program. (In other words, the marginal value of
the row that was used when the linearization was added.)

.. code-block:: aimms

    GMP::Linearization::GetLagrangeMultiplier(
         GMP,    ! (input) a generated mathematical program
         row,    ! (input) a scalar reference or row number
         linNo   ! (input) a linearization number
         )

Arguments
---------

    *GMP*
        An element in :aimms:set:`AllGeneratedMathematicalPrograms`.

    *row*
        A scalar reference to an existing nonlinear row in the matrix or the number of
        that row in the range :math:`\{ 0 .. m-1 \}` where :math:`m` is the
        number of rows in the matrix.

    *linNo*
        An integer scalar reference to the rows and columns of the
        linearization.

Return Value
------------

    The function returns the Lagrange multiplier used when adding the
    linearization of a row.

.. seealso::

    - The procedure :aimms:func:`GMP::Linearization::Add`.
