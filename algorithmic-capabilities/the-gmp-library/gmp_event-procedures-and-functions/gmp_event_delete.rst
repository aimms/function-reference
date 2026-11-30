.. aimms:procedure:: GMP::Event::Delete(Event)

.. _GMP::Event::Delete:

GMP::Event::Delete
==================

.. meta::
   :description: The procedure GMP::Event::Delete deletes an event that was created with GMP::Event::Create. See its syntax, arguments, return value and an example.
   :keywords: GMP::Event::Delete, GMP::Event, Delete, aimms procedure, GMP::Event Procedures and Functions, The GMP Library, Algorithmic Capabilities, function reference

The procedure :aimms:func:`GMP::Event::Delete` deletes an event.

.. code-block:: aimms

    GMP::Event::Delete(
         Event             ! (input) an event
         )

Arguments
---------

    *Event*
        An element in the set :aimms:set:`AllGMPEvents`.

Return Value
------------

    The procedure returns 1 on success, or 0 otherwise.

.. seealso::

    - The routines :aimms:func:`GMP::Event::Create`, :aimms:func:`GMP::Event::Reset` and :aimms:func:`GMP::Event::Set`.
    - :doc:`optimization-modeling-components/implementing-advanced-algorithms-for-mathematical-programs/synchronization-events` of the Language Reference.
