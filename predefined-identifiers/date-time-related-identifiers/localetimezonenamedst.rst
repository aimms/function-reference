.. aimms:set:: LocaleTimeZoneNameDST

.. _LocaleTimeZoneNameDST:

LocaleTimeZoneNameDST
=====================

.. meta::
   :description: The predefined string parameter LocaleTimeZoneNameDST contains the local name of all daylight saving time zones. Part of the aimms Function Reference.
   :keywords: LocaleTimeZoneNameDST, predefined identifier, Date-Time Related Identifiers, Predefined Identifiers, function reference

The predefined string parameter :aimms:set:`LocaleTimeZoneNameDST` contains the
local name of all daylight saving time zones.

.. code-block:: aimms

        StringParameter LocaleTimeZoneNameDST {
            IndexDomain  :  IndexTimeZones;
        }

.. seealso::

    The predeclared identifier :aimms:set:`LocaleTimeZoneName` contains the local name of all
    standard time zones.
