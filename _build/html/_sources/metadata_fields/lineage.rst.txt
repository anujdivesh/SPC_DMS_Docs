Lineage
=======

**Mandatory element for datasets or series of datasets. This Element is not required
if a service11 is being described. One occurrence allowed. Free text.**

The purpose of this element is to record information about the events or source data used
in the construction of the data resource.

Lineage includes the background information, history of the sources of data used and can
include data quality statements. The lineage element should include information about:
source material; data collection methods used; data processing methods used; quality
control processes. Please indicate any data collection standards used. Apart from
describing the process history, the overall quality of the dataset or series should be
included in the Lineage metadata element. This statement should contain any quality
information required for interoperability and/or valuable for use and evaluation of the
dataset or series. Acronyms should be expanded to their full text the first time they are
mentioned in the Lineage element. The abbreviated version of the term can be used from
then onwards.

**Example:**

.. code-block:: json

   {
     "lineage": "Data was collected using the National Marine Monitoring Programme (NMMP) data collection, processing and Quality Assurance Standard Operating Procedures (SOPs)"
   }

