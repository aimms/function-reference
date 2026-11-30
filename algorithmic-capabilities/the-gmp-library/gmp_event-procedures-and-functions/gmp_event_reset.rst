.. aimms:procedure:: GMP::Event::Reset(Event)

.. _GMP::Event::Reset:

GMP::Event::Reset
=================

.. meta::
   :description: The procedure GMP::Event::Reset resets an event, so that it can be set again by a solver session. See its syntax, arguments, return value and an example.
   :keywords: GMP::Event::Reset, GMP::Event, Reset, aimms procedure, GMP::Event Procedures and Functions, The GMP Library, Algorithmic Capabilities, function reference

The procedure :aimms:func:`GMP::Event::Reset` resets an event.

.. code-block:: aimms

    GMP::Event::Reset(
         Event             ! (input) an event
         )

Arguments
---------

    *Event*
        An element in the set :aimms:set:`AllGMPEvents`.

Return Value
------------

    The procedure returns 1 on success, or 0 otherwise.

.. note::

    The state of the event will be reset to the state just after creating
    the event.

.. seealso::

    - The routines :aimms:func:`GMP::Event::Create`, :aimms:func:`GMP::Event::Delete` and :aimms:func:`GMP::Event::Reset`.
    - :doc:`optimization-modeling-components/implementing-advanced-algorithms-for-mathematical-programs/synchronization-events` of the Language Reference.
