.. aimms:set:: LocaleTimeZoneName

.. _LocaleTimeZoneName:

LocaleTimeZoneName
==================

.. meta::
   :description: The predefined string parameter LocaleTimeZoneName contains the local name of all standard time zones. See its definition and how to use it in your model.
   :keywords: LocaleTimeZoneName, predefined identifier, Date-Time Related Identifiers, Predefined Identifiers, function reference

The predefined string parameter :aimms:set:`LocaleTimeZoneName` contains the
local name of all standard time zones.

.. code-block:: aimms

        StringParameter LocaleTimeZoneName {
             IndexDomain :  IndexTimeZones;
        }

.. seealso::

    The predeclared identifier :aimms:set:`LocaleTimeZoneNameDST` contains the local name of all
    daylight saving time zones.
