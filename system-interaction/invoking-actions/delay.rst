.. aimms:function:: Delay(delaytime)

.. _Delay:

Delay
=====

.. meta::
   :description: With the procedure Delay you can block the execution of your model for the indicated delay time. See its syntax, arguments, return value and an example.
   :keywords: Delay, aimms function, Invoking Actions, System Interaction, function reference

With the procedure :aimms:func:`Delay` you can block the execution of your model
for the indicated delay time. You can use this procedure, for instance,
when you want to display intermediate results on a page using the
procedure :aimms:func:`PageRefreshAll`.

.. code-block:: aimms

    Delay(
         delaytime          ! (input) scalar expression
         )

Arguments
---------

    *delaytime*
        The number of seconds that the execution should be blocked. Although the compiler is not flagging it, this should be a unitless expression.

.. seealso::

    The procedure :aimms:func:`PageRefreshAll`.
