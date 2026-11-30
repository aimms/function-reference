.. aimms:function:: cp::BeginBeforeEnd(firstActivity, secondActivity, delay)

.. _cp::BeginBeforeEnd:

cp::BeginBeforeEnd
==================

.. meta::
   :description: The function cp::BeginBeforeEnd returns 1 if activity a or b is absent, or if the begin of a plus a delay d is at most the end of b; otherwise 0.
   :keywords: cp::BeginBeforeEnd, cp, BeginBeforeEnd, aimms function, Scheduling Functions, Algorithmic Capabilities, function reference

The function ``cp::BeginBeforeEnd(a,b,d)`` returns 1 if one of the
activities :math:`a` and :math:`b` is absent, or if the begin of
activity :math:`a` plus a nonnegative time period :math:`d` is equal to
the begin of activity :math:`b`. The function
``cp::BeginBeforeEnd(a,b,d)`` is equivalent to

.. math:: \begin{array}{ll} a\texttt{.Present=0} & \vee \\ b\texttt{.Present=0} & \vee \\ a\texttt{.Begin} + d \leq b\texttt{.End} & \end{array}

\ This function is typically used in scheduling constraints to place a
sequencing restriction on activities.

.. code-block:: aimms

    cp::BeginBeforeEnd(
            firstActivity,   ! (input) an expression
            secondActivity,  ! (input) an expression
            delay            ! (optional) an expression
    )

Arguments
---------

    *firstActivity*
        An expression that results in an activity.

    *secondActivity*
        An expression that results in an activity.

    *delay*
        An optional expression that results in an integer number of time slots.
        This expression may involve variables. The default value of this
        expression is 0.

Return Value
------------

    This function returns 1 if the above condition is satisfied, and 0 if it
    is not.

.. seealso::

    -  The functions :aimms:func:`cp::BeginBeforeBegin` and :aimms:func:`cp::BeginAtEnd`.

    -  :doc:`optimization-modeling-components/constraint-programming/index` on Constraint Programming in the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__.
