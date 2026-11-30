.. _.txt:

.txt
====

.. meta::
   :description: The suffix .txt returns the contents of the text attribute of the identifier at hand. See its datatype, dimension and how to use it in your model.
   :keywords: txt, suffix, Common Suffices, Suffices, function reference

Definition
----------

    The ``.txt`` suffix returns the contents of the text attribute of the
    identifier at hand. When that attribute is empty it returns the name of
    the identifier itself.

Datatype
--------

    The value of a ``.txt`` suffix is a string.

Dimension
---------

    The ``.txt`` suffix is scalar.

.. note::

    -  This suffix is typically used with an index into the set :aimms:set:`AllIdentifiers`,
       as illustrated in the common example in :numref:`CommonSuffixExample`.

    -  See also :doc:`data-communication-components/data-initialization-verification-and-control/working-with-the-set-allidentifiers` of the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__.

    -  The GAMS equivalent name is ``.ts``.

    -  This suffix is deprecated.
