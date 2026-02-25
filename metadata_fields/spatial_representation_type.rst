Spatial Representation Type
===========================

**Conditional element. Mandatory for datasets and series of datasets. This element
is not required if a service8 is being described. Multiple occurrences allowed.
Controlled vocabulary, subset of MD_SpatialRepresentationTypeCode from ISO
19115.**

This element describes the method used to spatially represent geographic information.
The type in which the spatial data is represented may be of importance when evaluating
the fit for purpose of the datasets.
This element is regarded by the INSPIRE metadata technical guidance as interoperability
metadata for datasets and series. The element shall be populated with one or more of a
subset of codes from MD_SpatialRepresentationTypeCode that most appropriately
describe(s) the resource. Codes to be used are ‘vector’, ‘grid’, ‘tin’ and/or ‘textTable’. This
follows guidance from GEMINI.

**Codelist**

.. list-table::
	 :header-rows: 0

	 * - vector
		 - vector data is used to represent geographic data
	 * - grid
		 - grid data is used to represent geographic data
	 * - textTable
		 - textual or tabular data is used to represent geographic data
     * - tin
         - triangulated irregular network

**example**

.. code-block:: json

   {
     "spatial_representation_type": "vector"
   }


