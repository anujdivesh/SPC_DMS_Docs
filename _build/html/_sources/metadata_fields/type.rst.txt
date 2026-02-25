Type
====

**Mandatory element. One occurrence allowed. Controlled vocabulary.**

Identify the type of resource using the controlled vocabulary, MD_ScopeCode from ISO
19115. The resource type shall be a dataset, a series
(collection of datasets with a common specification) or a service. In the vast majority of
cases for MEDIN the resource type will be a dataset or a series.


**Type Table**

.. list-table::
	 :header-rows: 0

	 * - dataset
		 - Information applies to a single dataset
	 * - series
		 - Information applies to a group of datasets linked by a common specification
	 * - service
		 - Information applies to a facility to view, download data (e.g. web service)

**example**

.. code-block:: json

   {
     "type": "dataset"
   }


