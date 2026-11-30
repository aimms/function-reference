.. aimms:function:: ShowProgressWindow([do\_show])

.. _ShowProgressWindow:

ShowProgressWindow
==================

.. meta::
   :description: With the procedure ShowProgressWindow you programmatically open or close the aimms progress window. See its syntax, arguments, return value and an example.
   :keywords: ShowProgressWindow, aimms function, Page Functions, User Interface Related Functions, function reference

With the procedure :aimms:func:`ShowProgressWindow` you programmatically open or
close the AIMMS progress window.

.. code-block:: aimms

    ShowProgressWindow(
         [do_show]       ! (optional) scalar expression
         )

Arguments
---------

    *do\_show (optional)*
        A scalar 0-1 expression, indicating whether the progress window should
        be opened (value is 1) or should be closed (value is 0). The default is
        1.

.. seealso::

    The procedure :aimms:func:`ShowMessageWindow`.
