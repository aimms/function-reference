.. aimms:procedure:: UserColorDelete(color\_name)

.. _UserColorDelete:

UserColorDelete
===============

.. meta::
   :description: With the procedure UserColorDelete you can programmatically delete a color from the set of user colors. See its syntax, arguments, return value and an example.
   :keywords: UserColorDelete, aimms procedure, User Colors, User Interface Related Functions, function reference

With the procedure :aimms:func:`UserColorDelete` you can programmatically delete a
color from the set of user colors.

.. code-block:: aimms

    UserColorDelete(
         color_name            ! (input) scalar string expression
         )

Arguments
---------

    *color\_name*
        A string expression holding the name of the user color to delete.

Return Value
------------

    The procedure returns 1 if the color could be deleted successfully, or 0
    if the color does not exist, or is contained in the fixed set of project
    colors.

.. note::

    You can only delete user colors that have been added using the procedure
    :aimms:func:`UserColorAdd`. Colors added through the **Tools-User Colors** dialog
    box are fixed and cannot be deleted or modified.

.. seealso::

    :aimms:func:`UserColorAdd`, :aimms:func:`UserColorGetRGB`, :aimms:func:`UserColorModify`. User colors are discussed in full
    detail in :doc:`miscellaneous/user-interface-language-components/setting-colors-within-the-model`.
