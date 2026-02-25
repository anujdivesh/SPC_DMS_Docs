Temporal Reference
==================

**Mandatory element. Multiplicity as stated below. Controlled vocabulary and
Date/Time format, yyyy-mm-dd or yyyy-mm-ddThh:mm:ss**

The date of publication (i.e. the date at which the resource was made publicly available) is
mandatory for datasets, series of datasets and services, and shall be provided. The
temporal extent of the resource (e.g. the time period over which data were collected) is
mandatory for datasets and series of datasets and shall be provided. Temporal extent
should be provided for services where a temporal extent is relevant to the service. The
date of last revision or date of creation for the resource may also be provided. One
occurrence for each sub-element is allowed except for sub element 16.4 (Temporal extent)
where multiple temporal extents are allowed to describe datasets and series which are
temporally irregular.

**Example:**

.. code-block:: json

   {
     "temporal_coverage_from": "1998-01-01",
     "temporal_coverage_to": "2008-12-12"
   }

