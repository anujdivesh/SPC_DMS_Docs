Spatial Reference System
=======================

**Mandatory element. Multiple occurrences allowed. Controlled vocabulary.**

Describes the system of spatial referencing (typically a coordinate reference system
(CRS)) used in the resource. This should be derived from the EPSG register of geodetic
parameters (https://epsg.org/home.html).
The EPSG Registry allows users to search for coordinate reference systems by text string,
or via a map search.
If you know the title (e.g. WGS84) or type of CRS (e.g. vertical) then type this in the text
box on the left or on the drop down from the ‘EPSG Dataset’ menu at the top of the
window and click search. The name, code and further information is displayed. If you want
to search for a reference system in a particular part of the world (e.g. Northern Ireland
Grid) then you may do so by drawing a polygon in the Map window, then click search. The
website also provides a database of the reference systems and web services to access
the information.

**Example:**

.. code-block:: json

   {
     "crs_value": "EPSG:4326",
     "crs_description": "WGS 84 – World Geodetic System 1984, used by GPS, latitude/longitude coordinates."
   }

