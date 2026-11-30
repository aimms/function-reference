.. aimms:function:: ArcSinh(x)

.. _ArcSinh:

ArcSinh
=======

.. meta::
   :description: The function ArcSinh returns the inverse hyperbolic sine of a scalar numerical expression in aimms. See its syntax, arguments and return value.
   :keywords: ArcSinh, aimms function, Arithmetic Functions, Elementary Computational Operations, function reference

.. code-block:: aimms

    ArcSinh(
           x             ! (input) numerical expression
           )

Arguments
---------

    *x*
        A scalar numerical expression.

Return Value
------------

    The :aimms:func:`ArcSinh` function returns the inverse hyperbolic sine of *x* in
    the range from :math:`-\infty` to :math:`\infty`.


Graph
--------


.. image:: images/arcsinh.png
    :align: center


Example
-----------------


.. code-block:: aimms

	_p_returnA := arcSinH(-1e9); ! returns -21.416413017506
	_p_returnB := arcSinH(-1e3); ! returns -7.600902709542
	_p_returnC := arcsinH( 0.0); ! returns 0
	_p_returnD := arcSinH( 1e3); ! returns 7.600902709542
	_p_returnE := arcSinH( 1e9); ! returns 21.416413017506

.. note::

    The function :aimms:func:`ArcSinh` can be used in constraints of nonlinear
    mathematical programs.

.. seealso::

    -   The functions :aimms:func:`ArcCosh`, :aimms:func:`ArcTanh`, :aimms:func:`Sinh`.
    -   Arithmetic functions are discussed in full detail in :ref:`sec:expr.num.functions` of the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__.
    -   `Inverse Hyperbolic Functions (Wikipedia) <https://en.wikipedia.org/wiki/Inverse_hyperbolic_functions>`_.
