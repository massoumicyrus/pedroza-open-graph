# mail:0:1a1d5acfd14a6990

`mail:0:1a1d5acfd14a6990` · type `agency_submission_receipt` · [JSON](mail-0-1a1d5acfd14a6990-5fa92d3f.json)

## Record

- **id**: mail:0:1a1d5acfd14a6990
- **type**: agency_submission_receipt
- **name**: mail:0:1a1d5acfd14a6990
- **at**: 2026-11-13T16:10:46.000Z
- **attachment_metadata**: 

```json
[]
```

- **body_ref**: sha256:18c92880276d7b0e09326bb6184b164964e0e12b52631e6319e2737e470a6883
- **cc**: 
- **date_note**: Source event time is retained separately; this verified_at records canonical reconciliation, not the source event.
- **labels**: 

```json
[
 "UNREAD",
 "IMPORTANT",
 "CATEGORY_UPDATES",
 "INBOX"
]
```

- **observed_at**: `null`
- **observed_request_state**: Submitted — agency receipt verified
- **privacy_note**: Readable projection omits links carrying access credentials and private contact values. The original message remains in the owning mailbox.
- **provenance**: 

```json
[
 {
  "source_id": "source:mail:0:1a1d5acfd14a6990"
 }
]
```

- **provider_message_id**: 1a1d5acfd14a6990
- **public_text**: 

```
Napa County

************************************************************************


Your record request #26-1595 has been submitted successfully.

Thank you for contacting the County of Napa, CA.&nbsp;We are in receipt of your Public Records Request.&nbsp;Pursuant to Govt. Code section 7922.535, we anticipate providing you an initial response to your request within 10 days.



Should you have any questions, or if you would like to provide further information or clarification regarding your request, please reply to this email.



Thank you.





As the requester, you can always see the status of your
                  request by signing into the Napa County
                  portal.
                  




                  If you haven't already signed in, you may need to
                  activate or setup your account to get started.
                  Once your account is activated, you can communicate directly with the Napa County through NextRequest.


************************************************************************                          
Reply to this email or sign in to contact Napa County.<br><br>
             <a href="[link omitted]">Change your email settings</a> | <a href="[link omitted]">Visit our help center</a>

```

- **recipient**: [requester email]
- **representation**: text/plain
- **request_id**: request:napa-county:26-1595
- **sender**: Napa County Public Records <messages@nextrequest.com>
- **source_id**: source:mail:0:1a1d5acfd14a6990
- **subject**: Your Napa County public records request #26-1595 has been submitted.
- **verified_at**: 2026-11-16T08:30:44.409Z
- **visibility**: public

## Links out (this → other)

**correspondence_for_request** (1)

- [Project authorizations and official contact records outside prior requests](../public_records_request/request-napa-county-26-1595-cc383326.md) `request:napa-county:26-1595`

**in_case** (1)

- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../graph/pedroza-graph-4dca0885.md) `pedroza-graph`

**source_content** (1)

- [Source content 18c92880276d](../source_content/91/sha256-18c92880276d7b0e09326bb6184b164964e0e12b52631e6319e27-910aad12.md) `sha256:18c92880276d7b0e09326bb6184b164964e0e12b52631e6319e2737e470a6883`


## Edit history

- 2026-11-16T07:53:03.647Z edit: Reconcile canonical request, dated agency evidence and return references.
- 2026-11-16T08:30:47.891Z edit: Reconcile current request and task evidence without changing underlying agency or native task states.
- 2026-12-03T10:36:29.804Z edit: Remove the requester's own e-mail address from the public projection (owner decision 2026-12-02). Message ids and dates are kept; the address is replaced with [requester email].
