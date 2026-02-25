Limitation on Public Access
==========================

**Mandatory element. One occurrence allowed. Controlled vocabulary and free text.**

This element describes any restrictions imposed on accessing the resource for security
and other reasons. Please provide information on any limitations to access of resource
and the reasons for them. If different parts of the resource have different access
constraints, generate occurrences for each using instances of Sub element 20.2 as
required.

**Access Constraints**

.. list-table::
	 :header-rows: 0

	 * - open
		 -  Core data is considered fully open and unrestricted with no security considerations
	 * - private
		 - Recommended data may have access control defined.

**Example:**

.. code-block:: json

   {
     "access_constraints": "open"
   }

