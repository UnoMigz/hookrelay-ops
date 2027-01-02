### 2027-01-02
* **What Changed:** Endpoint now returns 202 Accepted; tested with /docs and curl.
* **What Broke & Learned:** Removed event_id on purpose and got 422 because it is required.