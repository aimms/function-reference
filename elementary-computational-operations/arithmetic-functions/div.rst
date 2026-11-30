.. aimms:function:: Div(x, y)

.. _Div:

Div
===

.. meta::
   :description: The function Div returns the integer quotient of two scalar numerical expressions in aimms. See its syntax, arguments, return value and an example.
   :keywords: Div, aimms function, Arithmetic Functions, Elementary Computational Operations, function reference

.. code-block:: aimms

    Div(
        x,      ! (input) numerical expression
        y       ! (input) numerical expression
        )

Arguments
---------

    *x*
        A scalar numerical expression.

    *y*
        A scalar numerical expression unequal to 0.
		
Return Value
------------

    The function :aimms:func:`Div` returns :math:`x` divided by :math:`y` rounded down
    to an integer.


Example
-----------------

.. code-block:: aimms

	_p_returnA := div( 8, 3 ); ! div( 8, 3 ) =   2
	_p_returnB := div( 8,-3 ); ! div( 8,-3 ) =  -3
	_p_returnC := div(-8, 3 ); ! div(-8, 3 ) =  -3
	_p_returnD := div(-8,-3 ); ! div(-8,-3 ) =   2

.. note::

    A run-time error results if *y* equals 0.

.. seealso::

    -   Arithmetic functions are discussed in full detail in :ref:`sec:expr.num.functions` of
        the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__.
    -   Function :aimms:func:`Mod`.