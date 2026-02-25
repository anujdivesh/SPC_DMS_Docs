Metadata Language
=================

**Mandatory element. One occurrence allowed. Controlled vocabulary.**


Describes the language used in documenting the metadata.
This element should be used to indicate the main language used in populating the
metadata for the resource. If a second language is used in some elements e.g. Alternative
title, the main language should still be used to populate this element.
Select the relevant 3-letter code(s) from the ISO 639-2 code list of languages. Additional
languages may be added to this list if required. A full list of recognized languages is available online at
http://www.loc.gov/standards/iso639-2/php/code_list.php

**Example:**

.. code-block:: json

   {
     "metadata_language": "English"
   }

