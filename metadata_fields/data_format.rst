Data Format
===========

**Mandatory for datasets and series, not applicable to services. Multiple
occurrences are allowed. Controlled vocabulary.**


Indicate the formats in which digital data can be provided for transfer. One or
more terms from this controlled vocabulary shall be used for the sub element ‘name of
format’. Sub element ‘version’ shall be populated with information about the version of the
resource transfer format(s) if known, and ‘unknown’ if no information is available.

Defined controlled vocabulary is available at http://vocab.nerc.ac.uk/collection/M01/current/.

**Example:**

.. code-block:: json

   {
     "data_format": "GIS",
   }

