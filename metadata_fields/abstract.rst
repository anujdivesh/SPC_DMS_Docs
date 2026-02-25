Abstract
========

**Mandatory element. Only one resource abstract allowed. Free text.**

The abstract should provide a clear and brief statement of the content of the resource (e.g.
dataset). It shall be a minimum of 100 characters in length and shall not be a duplicate of
the title. Metadata creators should include what has been recorded, what form the data
takes, what purpose it was collected for, and any limiting information, i.e. limits or caveats
on the use and interpretation of the data. Background methodology and quality information
should be entered into the Lineage element (Element 17). It is recommended that
acronyms and abbreviations are reproduced in full e.g. Centre for Environment, Fisheries
and Aquaculture Science (Cefas).
Restrictions relating to spatial resolution for metadata for services shall be expressed in
Resource abstract if they exist, and not in Element 18 Spatial Resolution

Example JSON:

.. code-block:: json

   {
     "abstract": "In 2012–2013 the Australian Government funded the PACCSAP program "
                  "to conduct a high-resolution airborne LiDAR (Light Detection and Ranging) "
                  "survey in Vanuatu to map coastal topography and bathymetry. The project "
                  "captured detailed elevation data for Efate Malekula and Espiritu Santo to "
                  "assess sea-level rise and coastal inundation risks supporting "
                  "climate-resilient infrastructure planning."
   }


