# API contract check

Run directly against the Mesa sandbox on 23 December 2026 from a cloud container. **This tests the API, not the voice agent.** Every status and result matched the case study.

| Call | HTTP | Round trip | Response (shortened) |
|---|---|---|---|
| verify 9100000201/4821 | 200 | 485ms | `{"verified":true,"mobile":"9100000201","name":"Rohit Kumar","plan":"Airtel Xstream Fiber 100","pincode":"560034","data_left_gb":2875,"data_total_gb":3300,"plan_expires_on":"2027-01-15","message":"Thank you, Rohit. You are on Airtel Xstream Fiber 100. You have 2875 GB of data left. Your p…` |
| verify 9100000202/1137 | 200 | 282ms | `{"verified":true,"mobile":"9100000202","name":"Sneha Patel","plan":"Airtel Unlimited 5G","pincode":"400076","data_left_gb":0,"data_total_gb":50,"plan_expires_on":"2026-12-31","message":"Thank you, Sneha. You are on Airtel Unlimited 5G. You have used all 50 GB of your data. Your plan is v…` |
| verify 9100000204/3388 | 200 | 287ms | `{"verified":true,"mobile":"9100000204","name":"Kiran Rao","plan":"Airtel Xstream Fiber 300","pincode":"400076","data_left_gb":3100,"data_total_gb":3300,"plan_expires_on":"2027-01-10","message":"Thank you, Kiran. You are on Airtel Xstream Fiber 300. You have 3100 GB of data left. Your pla…` |
| verify 9100000202/0000 | 200 | 315ms | `{"verified":false,"mobile":"9100000202","message":"The account number does not match. Please say the last four digits again."}` |
| verify 9100000999/1234 | 404 | 282ms | `{"error":"ACCOUNT_NOT_FOUND","message":"I could not find an account with this mobile number."}` |
| outage 560034 | 200 | 309ms | `{"pincode":"560034","area":"Koramangala, Bengaluru","outage":true,"cause":"Fiber cut on the main line","eta_spoken":"by 6 PM today","message":"There is a network outage in Koramangala, Bengaluru because of a fiber cut on the main line. We expect to fix it by 6 PM today."}` |
| outage 400076 | 200 | 310ms | `{"pincode":"400076","area":"Powai, Mumbai","outage":false,"message":"There is no network outage in your area right now."}` |
| outage 5600 | 422 | 327ms | `{"error":"BAD_REQUEST","message":"The field 'pincode' is not a 6-digit pincode.","field":"pincode"}` |
| line 9100000204 | 200 | 301ms | `{"mobile":"9100000204","result":"fault","fault_code":"ONT_LOS","fault_spoken":"Your fiber box is not getting a signal","self_fix":"Check that the green cable is tight at the box.","recommended_priority":"P2","message":"The test shows a problem. Your fiber box is not getting a signal. Check that…` |
| line 9100000201 | 200 | 306ms | `{"mobile":"9100000201","result":"ok","message":"The line test is fine. Your line is working."}` |
| line 9100000999 | 404 | 298ms | `{"error":"ACCOUNT_NOT_FOUND","message":"I could not find an account with this mobile number."}` |
| ticket | 200 | 286ms | `{"created":true,"ticket_id":"AT-47926","mobile":"9100000204","issue":"no_internet","priority":"P2","sla":"within 24 hours","message":"I have raised ticket A T 4 7 9 2 6. Our team will act on it within 24 hours."}` |
| ticket repeat | 200 | 287ms | `{"created":true,"ticket_id":"AT-47926","mobile":"9100000204","issue":"no_internet","priority":"P2","sla":"within 24 hours","message":"I have raised ticket A T 4 7 9 2 6. Our team will act on it within 24 hours."}` |
| ticket bad issue | 422 | 295ms | `{"error":"BAD_REQUEST","message":"The field 'issue' is not one of: no_internet, slow_speed, no_signal, billing, other.","field":"issue"}` |
| ticket P9 | 422 | 291ms | `{"error":"BAD_REQUEST","message":"The field 'priority' is not one of: P1, P2, P3.","field":"priority"}` |
| wrong key | 401 | 290ms | `{"error":"UNAUTHORIZED","message":"Missing or wrong API key. Send the header Authorization: Bearer <CLASS_KEY>."}` |
| wrong path | 404 | 292ms | `{"error":"NOT_FOUND","message":"No endpoint GET /v1/telecom/acounts. Check the URL in API.md."}` |
| outage 110017 | 200 | 279ms | `{"pincode":"110017","area":"Saket, Delhi","outage":false,"message":"There is no network outage in your area right now."}` |

Finding: the same ticket summary returned the same ticket ID, and the case study says the ID depends on the summary. A reworded second call could therefore return a different ID, so the agent must repeat the ID from memory and never call the tool again.
