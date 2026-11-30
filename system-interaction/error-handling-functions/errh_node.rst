.. aimms:function:: errh::Node(err, loc)

.. _errh::Node:

errh::Node
==========

.. meta::
   :description: The function errh::Node returns the identifier or node in which the error occurred. See its syntax, arguments, return value and an example.
   :keywords: errh::Node, errh, Node, aimms function, Error Handling Functions, System Interaction, function reference

The function :aimms:func:`errh::Node` returns the identifier or node in which the
error occurred.

.. code-block:: aimms

    errh::Node(
            err,  ! (input) an element
            loc   ! (optional input) an integer, default 1.
    )

Arguments
---------

    *err*
        An element in the set :aimms:set:`errh::PendingErrors` referencing an error.

    *loc*
        An integer in the range ``{ 1 .. errh::NumberOfLocations(err) }``.

Return Value
------------

    Returns an element in :aimms:set:`AllSymbols` if the information is available and the
    empty element otherwise.

.. note::

    When ``err`` does not reference an element in :aimms:set:`errh::PendingErrors` or when the
    current filter is the filter ``To Global Collector`` an additional error
    will be raised.


Example
-------

.. code-block:: aimms
    :linenos:

    block 
        pr_divideByZero();
    onerror _ep_err do
        _ep_node := errh::Node(_ep_err);
        errh::MarkAsHandled( _ep_err, 1 );
    endblock ;

Afterwards:

.. code-block:: aimms


    _ep_node = 'chapterSystem::sectionError::pr_divideByZero'

.. seealso::

    The functions :aimms:func:`errh::Attribute`, :aimms:func:`errh::Line` and :aimms:func:`errh::NumberOfLocations`.
