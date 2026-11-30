.. aimms:set:: LocaleLongDateFormat

.. _LocaleLongDateFormat:

LocaleLongDateFormat
====================

.. meta::
   :description: The predefined string parameter LocaleLongDateFormat holds the aimms date-time format that matches the long date format of the system locale.
   :keywords: LocaleLongDateFormat, predefined identifier, Date-Time Related Identifiers, Predefined Identifiers, function reference

The predefined string parameter :aimms:set:`LocaleLongDateFormat` contains the
AIMMS date-time format equivalent with the long date format as specified
in the current system locale.

.. code-block:: aimms

        StringParameter LocaleLongDateFormat;

Definition
----------

    The string parameter :aimms:set:`LocaleLongDateFormat` contains the AIMMS
    date-time format equivalent with the long date format as specified in
    the current system locale.

Updatability
------------

    During system startup, the string parameter :aimms:set:`LocaleLongDateFormat` is
    computed on the basis of the information in the current system locale.
    The contents of the string parameter cannot be modified.

.. note::

    The string parameter :aimms:set:`LocaleLongDateFormat` can be used, for instance,
    in the ``TimeslotFormat`` attribute of a ``Calendar``. The current
    system locale can be modified through the **Regional Settings** dialog
    box in the Windows **Control Panel**.

.. seealso::

    The string parameters :aimms:set:`LocaleShortDateFormat`, :aimms:set:`LocaleTimeFormat`. Calendars are discussed in
    full detail in :doc:`advanced-language-components/time-based-modeling/calendars` of the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__, date-time formats
    in :doc:`advanced-language-components/time-based-modeling/format-of-time-slots-and-periods`
