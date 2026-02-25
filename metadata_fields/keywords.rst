Keywords
========

**Mandatory element. Multiple keywords allowed. Controlled vocabularies.**

The purpose of this element is to indicate the general subject area(s) of the data resource
using key words. This enables searches to eliminate resources that are of no interest to
users.
Keywords should be chosen using the code list options given below. OAI harvesting
keywords should be linked to the data resource as described below if the metadata record
is being submitted to MEDIN and to data.gov.uk.
In addition, if a spatial data service is being described, then a keyword defining the
category or subcategory of the service using its language neutral name as defined in Part
D 4 of the Metadata Implementing Rules shall be given.
The entry shall consist of two sub-elements: the keywords and reference to the controlled
vocabulary used as shown in the sub elements below.

Link: `www.eionet.europa.eu/gemet/en/inspire-themes/ <https://www.eionet.europa.eu/gemet/en/inspire-themes/>`_

**Example:**

.. code-block:: json

   {
     "keywords": ["Buildings","Elevation"]
   }

