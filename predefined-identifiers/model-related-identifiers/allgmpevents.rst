.. aimms:set:: AllGMPEvents

.. _AllGMPEvents:

AllGMPEvents
============

.. meta::
   :description: The predefined set AllGMPEvents contains all events created with GMP::Event::Create, used with asynchronous solver sessions. See how to use it in your model.
   :keywords: AllGMPEvents, predefined identifier, Model Related Identifiers, Predefined Identifiers, function reference

The predefined set :aimms:set:`AllGMPEvents` contains all GMP Events.

.. code-block:: aimms

        Set AllGMPEvents {
            SubsetOf     :  AllSolverSessionCompletionObjects;
            Index        :  IndexGMPEvents;
        }

Definition
----------

    The set :aimms:set:`AllGMPEvents` contains all GMP events used by the functions
    :aimms:func:`GMP::Event::Create`, :aimms:func:`GMP::Event::Delete`, :aimms:func:`GMP::Event::Reset`,
    and :aimms:func:`GMP::Event::Set`.

.. seealso::

    The functions :aimms:func:`GMP::Event::Create`, :aimms:func:`GMP::Event::Delete`, :aimms:func:`GMP::Event::Reset`, and :aimms:func:`GMP::Event::Set`, and the
    predeclared identifier :aimms:set:`AllSolverSessionCompletionObjects`.
