Geographical Bounding Box
========================

**Mandatory element for datasets and series, conditional for services on their being a
defined extent for the service. Multiple occurrences of each sub-element allowed.
Numeric and controlled vocabulary.**

The purpose of this element is to record the geographic extent that is covered by the
metadata resource. This extent range is recorded as one or more bounding boxes that
have positional information expressed as decimal degrees longitude and latitude. A
minimum of two decimal places shall be provided for each coordinate.
Multiple bounding boxes are acceptable and can be used to describe resources that have
a disparate geographic coverage; each bounding box must only have one occurrence of
the east, west, north and south sub-elements.
Latitudes between 0 and 90N, and longitudes between 0 and 180E should be expressed
as positive numbers, and latitudes between 0 and 90S, and longitudes between 0 and
180W should be expressed as negative numbers.
In the event that a single point is being described, the east bounding longitude should
equal the west bounding longitude, and the north bounding latitude and south bounding
latitude should be equal.
The latitude and longitude of the bounding box(es) is implicitly in WGS84.

**Example:**

.. code-block:: json

   {
     "west_bounding_longitude": " 167.97039160881576 ",
     "east_bounding_longitude": "168.75039066191673",
     "south_bounding_latitude": "-17.8385401135108",
     "north_bounding_latitude": "-17.4981527114985"
   }

