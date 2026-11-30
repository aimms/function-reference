.. aimms:function:: ArcCos(x)

.. _ArcCos:

ArcCos
======

.. meta::
   :description: The function ArcCos returns the arc cosine of a scalar numerical expression in the range [-1,1], in radians. See its syntax, arguments and return value.
   :keywords: ArcCos, aimms function, Arithmetic Functions, Elementary Computational Operations, function reference

.. code-block:: aimms

    ArcCos(
          x             ! (input) numerical expression
          )

Arguments
---------

    *x*
        A scalar numerical expression in the range :math:`[-1,1]`.

Return Value
------------

    The :aimms:func:`ArcCos` function returns the arccosine of *x* in the range :math:`0` to
    :math:`\pi` radians.

		
Graph
-----------------

.. image:: images/arccos.png
    :align: center


Example
-----------

.. code-block:: aimms

	_p_returnM1 := arcCos(-1); ! returns pi
	_p_returnZ  := arcCos( 0); ! returns half pi
	_p_returnP1 := arcCos( 1); ! returns 0

.. note::

    -  A run-time error results if *x* is outside the range :math:`[-1,1]`.

    -  The function :aimms:func:`ArcCos` can be used in constraints of nonlinear
       mathematical programs.

.. seealso::

    -   The functions :aimms:func:`ArcSin`, :aimms:func:`ArcTan`, :aimms:func:`Cos`.
    -   Arithmetic functions are discussed in full detail in :ref:`sec:expr.num.functions` of the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__.
    -   `Inverse Trigonometric Functions (Wikipedia) <https://en.wikipedia.org/wiki/Inverse_trigonometric_functions>`_.
