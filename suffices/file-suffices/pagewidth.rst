.. _.PageWidth:

.PageWidth
==========

.. meta::
   :description: The file suffix .PageWidth controls the maximum number of characters per line. See its datatype, dimension and how to use it in your model.
   :keywords: PageWidth, suffix, File Suffices, Suffices, function reference

Definition
----------

    The file suffix ``.PageWidth`` controls the maximum number of characters
    per line. When specified it overrides the option ``listing_page_width``.

Datatype
--------

    The value of the ``.PageWidth`` suffix is an integer in the range
    {30..32767}.

.. note::

    -  The suffix ``.PageWidth`` is initialized to ``-1``. AIMMS considers
       it specified when its value is not equal to ``-1``.

    -  The equivalent GAMS and AIMMS 2 name is ``.pw``.

    -  See also :doc:`data-communication-components/text-reports-and-output-listing/structuring-a-page-in-page-mode` of the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`__.
