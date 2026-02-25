Metadata Standard Name
======================

**Mandatory element. One occurence allowed. Free text.**

This element is to identify the metadata standard used to create the metadata. Select one
option from NERC Vocabulary Server code list M25 at
http://vocab.nerc.ac.uk/collection/M25/current/. For MEDIN discovery metadata profiles, it
shall be populated with the text ‘MEDIN’.

**Example:**

.. code-block:: json

   {
     "metadata_standard_name": "MEDIN",
   }
