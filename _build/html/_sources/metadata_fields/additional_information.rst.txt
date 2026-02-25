Additional Information
======================

**Optional element for datasets or series of datasets. This Element is not required if a
service12 is being described. Single occurrence allowed. Free text.**


The purpose of this element is to record relevant information that does not clearly belong
in another element. This may be a reference to a web location that provides valuable
information, through a URL, a document reference or a Digital Object Identifier (DOI) that
points to a deferencing service or landing page for an information source.
Information about access to the resource should not be in this element, but should be
provided in Element 5 ‘Resource Locator’.
Information about licencing or fees should be provided in Element 20 ‘Limitations on public
access’.

**Example:**

.. code-block:: json

   {
     "additional_information": "https:\www.pacificclimatechange.net/document/pacific-australia-climate-change-science-and-adaptation-planning-paccsap-vanuatu-lidar?"
   }

