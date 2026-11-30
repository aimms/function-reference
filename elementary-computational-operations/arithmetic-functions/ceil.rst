.. aimms:function:: Ceil(x)

.. _Ceil:

Ceil
====

.. meta::
   :description: The function Ceil rounds a scalar numerical expression up to the nearest integer, its ceiling. See its syntax, arguments, return value and an example.
   :keywords: Ceil, aimms function, Arithmetic Functions, Elementary Computational Operations, function reference

.. code-block:: aimms

    Ceil(
        x             ! (input) numerical expression
        )

Arguments
---------

    *x*
        A scalar numerical expression.

Return Value
------------

    The function :aimms:func:`Ceil` returns the smallest integer value :math:`\geq` *x*.


Example
-----------------

.. code-block:: aimms

	_p_returnA := ceil(-1.00); ! returns -1
	_p_returnB := ceil(-0.99); ! returns  0
	_p_returnC := ceil( 0   ); ! returns  0
	_p_returnD := ceil( 0.99); ! returns  1

.. note::

    -  The function :aimms:func:`Ceil` will round to the nearest integer, if it lies
       within the equality tolerances ``equality_absolute_tolerance`` and
       ``equality_relative_tolerance``.

    -  The function :aimms:func:`Ceil` can be used in the constraints of nonlinear
       mathematical programs. However, nonlinear solvers may experience
       convergence problems around integer values.

    -  When the numerical expression contains a unit, the function :aimms:func:`Ceil`
       will first convert the expression to the corresponding base unit,
       before evaluating the function itself.

.. seealso::

    - The functions :aimms:func:`Floor`, :aimms:func:`Round`, :aimms:func:`Precision`, :aimms:func:`Trunc`. 
    - Arithmetic functions are discussed in full detail in :ref:`sec:expr.num.functions` of the Language Reference. 
    - Numeric tolerances are discussed in :ref:`sec:expr.num.functions` of the Language Reference.
