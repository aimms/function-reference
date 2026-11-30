.. aimms:function:: SecurityPeriodicDurationModified(SettlementDate, MaturityDate, ParValue, Redemption, Frequency, CouponRate, Yield, Basis)

.. _SecurityPeriodicDurationModified:

SecurityPeriodicDurationModified
================================

.. meta::
   :description: The function SecurityPeriodicDurationModified returns the modified Macauley duration of a security that pays interest at the end of each coupon period.
   :keywords: SecurityPeriodicDurationModified, aimms function, Securities, Financial Functions, Elementary Computational Operations, function reference

The function :aimms:func:`SecurityPeriodicDurationModified` returns the modified
Macauley duration of a security that pays interest at the end of each
coupon period.

.. code-block:: aimms

    SecurityPeriodicDurationModified(
        SettlementDate, ! (input) scalar string expression
        MaturityDate,   ! (input) scalar string expression
        ParValue,       ! (input) numerical expression
        Redemption,     ! (input) numerical expression
        Frequency,      ! (input) numerical expression
        CouponRate,     ! (input) numerical expression
        Yield,          ! (input) numerical expression
        [Basis]         ! (optional) numerical expression
        )

Arguments
---------

    *SettlementDate*
        The date of settlement of the security. *SettlementDate* must be in date
        format.

    *MaturityDate*
        The date of maturity of the security. *MaturityDate* must also be in
        date format and must be a date after *SettlementDate*.

    *ParValue*
        The starting value of the security at issue date. *ParValue* must be a
        positive real number.

    *Redemption*
        The amount repaid for the security at the maturity date. *Redemption*
        must be a positive real number.

    *Frequency*
        The number of coupon payments in one year. *Frequency* must be 1
        (annual), 2 (semi-annual) or 4 (quarterly).

    *CouponRate*
        The annual interest rate of the security as a percentage of the par
        value. *CouponRate* must be a nonnegative real number.

    *Yield*
        The yield of the security. *Yield* must be a nonnegative real number.

    *Basis*
        The day-count basis method to be used. The default is 1.

Return Value
------------

    The function :aimms:func:`SecurityPeriodicDurationModified` returns the modified
    Macauley duration of a security that pays interest at the end of each
    coupon period.

Equation
--------

    The modified duration :math:`D_{\textit{mod}}` is computed through the
    equation

    .. math:: D_{\textit{mod}} = \frac{D}{1+\frac{r_y}{f}}

    \ where :math:`D` is the Macauley duration.

.. note::

    -  This function can be used in an objective function or constraint and
       the input parameters *ParValue*, *Redemption*, *CouponRate*, and
       *Yield* can be used as a variable.

    -  The function :aimms:func:`SecurityPeriodicDurationModified` is similar to the
       Excel function `MDURATION <https://support.microsoft.com/en-us/office/mduration-function-b3786a69-4f20-469a-94ad-33e5b90a763c>`_.


Example
-------

The code:

.. code-block:: aimms

	_p_spdm := SecurityPeriodicDurationModified(
		SettlementDate :  "2024-01-01", 
		MaturityDate   :  "2044-01-01", 
		ParValue       :  100, 
		Redemption     :  100, 
		Frequency      :  1, 
		CouponRate     :  0.08, 
		Yield          :  0.08, 
		Basis          :  1);
	block where single_column_display := 1, listing_number_precision := 6 ;
		display _p_spdm ;
	endblock ;

Results in:

.. code-block:: aimms

    _p_spdm := 9.818147 ;

.. seealso::

    *  The function :aimms:func:`SecurityPeriodicDuration`. 
	*  Day count basis :ref:`methods<ff.dcb>`. 
	*  General :ref:`equations<ff.sec.coupn>` for securities with multiple coupons.
