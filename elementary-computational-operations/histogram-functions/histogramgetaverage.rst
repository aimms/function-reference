.. aimms:function:: HistogramGetAverage(histogram_id)

.. _HistogramGetAverage:

HistogramGetAverage
===================

.. meta::
   :description: The function HistogramGetAverage returns the arithmetic mean of all observations in a histogram. See its syntax, arguments, return value and an example.
   :keywords: HistogramGetAverage, aimms function, Histogram Functions, Elementary Computational Operations, function reference

The function :aimms:func:`HistogramGetAverage` returns the arithmetic mean of all
observations in a histogram.

.. code-block:: aimms

    HistogramGetAverage(
         histogram_id         ! (input) a scalar number
         )

Arguments
---------

    *histogram\_id*
        A scalar value representing a histogram that was previously created
        using the :aimms:func:`HistogramCreate` function.

Return Value
------------

    The function returns the arithmetic mean of all observations added to
    the histogram.

.. seealso::

    - The functions :aimms:func:`HistogramCreate`, :aimms:func:`HistogramGetObservationCount`, :aimms:func:`HistogramGetDeviation`, :aimms:func:`HistogramGetSkewness`, :aimms:func:`HistogramGetKurtosis`.
    - Histogram support in AIMMS is discussed in full detail in :doc:`appendices/distributions-statistical-operators-and-histogram-functions/creating-histograms` of the `Language Reference <https://documentation.aimms.com/language-reference/index.html>`_.
