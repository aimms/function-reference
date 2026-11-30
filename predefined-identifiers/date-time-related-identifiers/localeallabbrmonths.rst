.. aimms:set:: LocaleAllAbbrMonths

.. _LocaleAllAbbrMonths:

LocaleAllAbbrMonths
===================

.. meta::
   :description: The predefined set LocaleAllAbbrMonths contains the abbreviated names of all months according the current system locale.
   :keywords: LocaleAllAbbrMonths, predefined identifier, Date-Time Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`LocaleAllAbbrMonths` contains the abbreviated
names of all months according the current system locale.

.. code-block:: aimms

        Set LocaleAllAbbrMonths {
            Index      :  LocaleIndexAbbrMonths;
        }

Definition
----------

    The set :aimms:set:`LocaleAllAbbrMonths` contains the abbreviated names of all
    months according to the current system locale.

Updatability
------------

    During system startup, the set :aimms:set:`LocaleAllAbbrMonths` is filled with
    the set of abbreviated month names according to the current system
    locale. The contents of the set cannot be modified.

.. note::

    The set :aimms:set:`LocaleAllAbbrMonths` can be used to construct a date-time
    format specification as specified in :doc:`advanced-language-components/time-based-modeling/format-of-time-slots-and-periods` Such date-time format
    specifications are required, for instance, in the ``TimeslotFormat``
    attribute of a ``Calendar``. The current system locale can be modified
    through the **Regional Settings** dialog box in the Windows **Control
    Panel**.

.. seealso::

    The sets :aimms:set:`AllAbbrMonths`, :aimms:set:`AllMonths`, :aimms:set:`LocaleAllMonths`. Calendars are discussed in
    full detail in :doc:`advanced-language-components/time-based-modeling/calendars` of the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__, date-time formats
    in :doc:`advanced-language-components/time-based-modeling/format-of-time-slots-and-periods`
