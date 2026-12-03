# graph/ — the graph as folders of files

Every public object of the Pedroza / Napa graph has two files here: `<name>.md` to read and `<name>.json`
for programs. Both list the object's relationships, and each relationship links to the other object's file,
so you can follow the graph by clicking. Data version: dataset `2f6ed0c247e86b38de965ab61a751cf8dd88647a6b6416d84579fda864e0beb0`, live revision `4181`.

## Find an object

- By type: the table below. Each type folder has a README listing every object in it.
- By name: search `data/index.tsv` (id, type, name), or use GitHub's file finder (press `t`) and type a word.
- By id (works for programs, no search needed):
  1. compute `sha256(id)` and take its first two hex characters `xx`;
  2. read `graph/_lookup/xx.json`; it maps every id (and every alias) starting with `xx` to its file.

## Use it as a web API

Every file is served at `https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/<path>`, read-only, no key, with CORS. So for example:

```
GET https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/graph/_lookup/<xx>.json          id -> path
GET https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/<path>.json                       one object, its record and its relationships
GET https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/graph/<type>/index.json           every object of one type (id, name, path)
```

In each object JSON: `record` is the object as published; `out` / `in` group its relationships by relation
name, each with `count` (true total) and up to 200 listed neighbours (`id`, `name`, `path`). Complete
relationship lists are in `data/edges.part-*.jsonl`.

## Special folders

- `_sheets/` — spreadsheet rows the graph was built from, one page per sheet tab, row by row.
- `_files/` — original documents (PDF, XLSX) that the graph stores inside `source_content` objects, decoded.
- `_lookup/` — id → file maps, described above.

## Types

| Type | Objects | Folder |
|---|---:|---|
| `source_observation` | 140,727 | [_sheets/](_sheets/README.md) |
| `fact` | 32,627 | [fact/](fact/README.md) |
| `source_value` | 23,185 | [_sheets/](_sheets/README.md) |
| `matter` | 10,898 | [matter/](matter/README.md) |
| `source_link_cited_by_workbook` | 4,867 | [source_link_cited_by_workbook/](source_link_cited_by_workbook/README.md) |
| `license` | 2,257 | [license/](license/README.md) |
| `document` | 2,244 | [document/](document/README.md) |
| `person` | 1,823 | [person/](person/README.md) |
| `source_content` | 1,424 | [source_content/](source_content/README.md) |
| `organization` | 1,278 | [organization/](organization/README.md) |
| `site` | 672 | [site/](site/README.md) |
| `entity` | 647 | [entity/](entity/README.md) |
| `decision` | 555 | [decision/](decision/README.md) |
| `thing` | 523 | [thing/](thing/README.md) |
| `public_records_request` | 394 | [public_records_request/](public_records_request/README.md) |
| `protocol_task` | 305 | [protocol_task/](protocol_task/README.md) |
| `sheet_reported_task` | 288 | [sheet_reported_task/](sheet_reported_task/README.md) |
| `company` | 282 | [company/](company/README.md) |
| `business` | 278 | [business/](business/README.md) |
| `donor` | 209 | [donor/](donor/README.md) |
| `proposed_evidence_acquisition` | 183 | [proposed_evidence_acquisition/](proposed_evidence_acquisition/README.md) |
| `parcel` | 161 | [parcel/](parcel/README.md) |
| `gmail_message` | 155 | [gmail_message/](gmail_message/README.md) |
| `web_page` | 132 | [web_page/](web_page/README.md) |
| `records-demand` | 127 | [records_demand/](records_demand/README.md) |
| `agency` | 112 | [agency/](agency/README.md) |
| `agency_submission_receipt` | 81 | [agency_submission_receipt/](agency_submission_receipt/README.md) |
| `outbound_message` | 66 | [outbound_message/](outbound_message/README.md) |
| `records-custodian` | 60 | [records_custodian/](records_custodian/README.md) |
| `released_agency_document` | 55 | [released_agency_document/](released_agency_document/README.md) |
| `place` | 52 | [place/](place/README.md) |
| `org` | 51 | [org/](org/README.md) |
| `sheet_tab` | 48 | [sheet_tab/](sheet_tab/README.md) |
| `agency_request_update` | 45 | [agency_request_update/](agency_request_update/README.md) |
| `property` | 45 | [property/](property/README.md) |
| `project` | 44 | [project/](project/README.md) |
| `contract` | 43 | [contract/](contract/README.md) |
| `agency_release_notice` | 42 | [agency_release_notice/](agency_release_notice/README.md) |
| `committee` | 27 | [committee/](committee/README.md) |
| `article` | 25 | [article/](article/README.md) |
| `operator` | 25 | [operator/](operator/README.md) |
| `facility` | 24 | [facility/](facility/README.md) |
| `case` | 22 | [case/](case/README.md) |
| `event` | 22 | [event/](event/README.md) |
| `native_task` | 21 | [native_task/](native_task/README.md) |
| `official_custodian` | 20 | [official_custodian/](official_custodian/README.md) |
| `task` | 19 | [task/](task/README.md) |
| `agency_closure_notice` | 18 | [agency_closure_notice/](agency_closure_notice/README.md) |
| `water_right` | 18 | [water_right/](water_right/README.md) |
| `resolution-task` | 16 | [resolution_task/](resolution_task/README.md) |
| `firm` | 15 | [firm/](firm/README.md) |
| `ontology` | 15 | [ontology/](ontology/README.md) |
| `permit` | 15 | [permit/](permit/README.md) |
| `address-cluster` | 12 | [address_cluster/](address_cluster/README.md) |
| `google_workbook` | 12 | [google_workbook/](google_workbook/README.md) |
| `production` | 12 | [production/](production/README.md) |
| `statement` | 12 | [statement/](statement/README.md) |
| `correspondence` | 11 | [correspondence/](correspondence/README.md) |
| `official_public_source` | 11 | [official_public_source/](official_public_source/README.md) |
| `trust` | 11 | [trust/](trust/README.md) |
| `instrument` | 10 | [instrument/](instrument/README.md) |
| `law/policy` | 10 | [law_policy/](law_policy/README.md) |
| `secured-party` | 10 | [secured_party/](secured_party/README.md) |
| `hypothesis` | 9 | [hypothesis/](hypothesis/README.md) |
| `media outlet` | 8 | [media_outlet/](media_outlet/README.md) |
| `intermediary` | 7 | [intermediary/](intermediary/README.md) |
| `law` | 7 | [law/](law/README.md) |
| `federal-award` | 6 | [federal_award/](federal_award/README.md) |
| `government_body` | 7 | [government_body/](government_body/README.md) |
| `grand-jury-term` | 6 | [grand_jury_term/](grand_jury_term/README.md) |
| `parcel_area` | 6 | [parcel_area/](parcel_area/README.md) |
| `ballot measure` | 5 | [ballot_measure/](ballot_measure/README.md) |
| `category` | 5 | [category/](category/README.md) |
| `county-agreement` | 5 | [county_agreement/](county_agreement/README.md) |
| `public_office` | 5 | [public_office/](public_office/README.md) |
| `winery` | 5 | [winery/](winery/README.md) |
| `agreement` | 4 | [agreement/](agreement/README.md) |
| `place/resource` | 4 | [place_resource/](place_resource/README.md) |
| `property/business` | 4 | [property_business/](property_business/README.md) |
| `story` | 4 | [story/](story/README.md) |
| `thread_reply_or_forward` | 4 | [thread_reply_or_forward/](thread_reply_or_forward/README.md) |
| `agency_generic_auto_acknowledgment` | 3 | [agency_generic_auto_acknowledgment/](agency_generic_auto_acknowledgment/README.md) |
| `contract-chain` | 3 | [contract_chain/](contract_chain/README.md) |
| `county-department` | 3 | [county_department/](county_department/README.md) |
| `county-office` | 3 | [county_office/](county_office/README.md) |
| `material-path` | 3 | [material_path/](material_path/README.md) |
| `media` | 3 | [media/](media/README.md) |
| `place/facility` | 3 | [place_facility/](place_facility/README.md) |
| `place/policy` | 3 | [place_policy/](place_policy/README.md) |
| `registered-agent` | 3 | [registered_agent/](registered_agent/README.md) |
| `role` | 3 | [role/](role/README.md) |
| `session-cluster` | 3 | [session_cluster/](session_cluster/README.md) |
| `subpoena` | 3 | [subpoena/](subpoena/README.md) |
| `temporal-cluster` | 3 | [temporal_cluster/](temporal_cluster/README.md) |
| `agency/court` | 2 | [agency_court/](agency_court/README.md) |
| `agency_production` | 2 | [agency_production/](agency_production/README.md) |
| `board-action` | 2 | [board_action/](board_action/README.md) |
| `complaint` | 2 | [complaint/](complaint/README.md) |
| `contact` | 2 | [contact/](contact/README.md) |
| `development project` | 2 | [development_project/](development_project/README.md) |
| `family` | 2 | [family/](family/README.md) |
| `graph` | 2 | [graph/](graph/README.md) |
| `investigation` | 2 | [investigation/](investigation/README.md) |
| `nonprofit` | 2 | [nonprofit/](nonprofit/README.md) |
| `office` | 2 | [office/](office/README.md) |
| `outlet` | 2 | [outlet/](outlet/README.md) |
| `pac` | 2 | [pac/](pac/README.md) |
| `pattern` | 2 | [pattern/](pattern/README.md) |
| `people` | 2 | [people/](people/README.md) |
| `platform` | 2 | [platform/](platform/README.md) |
| `settlement` | 2 | [settlement/](settlement/README.md) |
| `state-award` | 2 | [state_award/](state_award/README.md) |
| `website` | 2 | [website/](website/README.md) |
| `address` | 1 | [address/](address/README.md) |
| `agency/person` | 1 | [agency_person/](agency_person/README.md) |
| `agency/program` | 1 | [agency_program/](agency_program/README.md) |
| `agency_acknowledgment_with_tracking_number` | 1 | [agency_acknowledgment_with_tracking_number/](agency_acknowledgment_with_tracking_number/README.md) |
| `agent` | 1 | [agent/](agent/README.md) |
| `award` | 1 | [award/](award/README.md) |
| `ballot initiative` | 1 | [ballot_initiative/](ballot_initiative/README.md) |
| `ballot measures` | 1 | [ballot_measures/](ballot_measures/README.md) |
| `board` | 1 | [board/](board/README.md) |
| `body` | 1 | [body/](body/README.md) |
| `brand` | 1 | [brand/](brand/README.md) |
| `business-name` | 1 | [business_name/](business_name/README.md) |
| `business/place` | 1 | [business_place/](business_place/README.md) |
| `canonical_article_revision` | 1 | [canonical_article_revision/](canonical_article_revision/README.md) |
| `city` | 1 | [city/](city/README.md) |
| `cluster` | 1 | [cluster/](cluster/README.md) |
| `company/project` | 1 | [company_project/](company_project/README.md) |
| `comparison-set` | 1 | [comparison_set/](comparison_set/README.md) |
| `county staff` | 1 | [county_staff/](county_staff/README.md) |
| `county-agency` | 1 | [county_agency/](county_agency/README.md) |
| `court-case` | 1 | [court_case/](court_case/README.md) |
| `database` | 1 | [database/](database/README.md) |
| `discarded-dose account of person` | 1 | [discarded_dose_account_of_person/](discarded_dose_account_of_person/README.md) |
| `documentary` | 1 | [documentary/](documentary/README.md) |
| `dose to person` | 1 | [dose_to_person/](dose_to_person/README.md) |
| `enforcement-order` | 1 | [enforcement_order/](enforcement_order/README.md) |
| `facility/place` | 1 | [facility_place/](facility_place/README.md) |
| `family/company` | 1 | [family_company/](family_company/README.md) |
| `federal-payments` | 1 | [federal_payments/](federal_payments/README.md) |
| `government body` | 1 | [government_body/](government_body/README.md) |
| `historical_author_note` | 1 | [historical_author_note/](historical_author_note/README.md) |
| `historical_person_export_attachment` | 1 | [historical_person_export_attachment/](historical_person_export_attachment/README.md) |
| `historical_private_note` | 1 | [historical_private_note/](historical_private_note/README.md) |
| `inc` | 1 | [inc/](inc/README.md) |
| `item` | 1 | [item/](item/README.md) |
| `law-firm` | 1 | [law_firm/](law_firm/README.md) |
| `legal body` | 1 | [legal_body/](legal_body/README.md) |
| `litigation` | 1 | [litigation/](litigation/README.md) |
| `lp` | 1 | [lp/](lp/README.md) |
| `name` | 1 | [name/](name/README.md) |
| `native_task_api` | 1 | [native_task_api/](native_task_api/README.md) |
| `native_task_receipt` | 1 | [native_task_receipt/](native_task_receipt/README.md) |
| `organization/website` | 1 | [organization_website/](organization_website/README.md) |
| `organizer` | 1 | [organizer/](organizer/README.md) |
| `other` | 1 | [other/](other/README.md) |
| `personnel-litigation` | 1 | [personnel_litigation/](personnel_litigation/README.md) |
| `personnel-settlement` | 1 | [personnel_settlement/](personnel_settlement/README.md) |
| `policy` | 1 | [policy/](policy/README.md) |
| `private_historical_handoff` | 1 | [private_historical_handoff/](private_historical_handoff/README.md) |
| `procedural-defect` | 1 | [procedural_defect/](procedural_defect/README.md) |
| `process` | 1 | [process/](process/README.md) |
| `public_article_snapshot` | 1 | [public_article_snapshot/](public_article_snapshot/README.md) |
| `recall-effort` | 1 | [recall_effort/](recall_effort/README.md) |
| `report` | 1 | [report/](report/README.md) |
| `request_text_packet` | 1 | [request_text_packet/](request_text_packet/README.md) |
| `session` | 1 | [session/](session/README.md) |
| `special-district` | 1 | [special_district/](special_district/README.md) |
| `state` | 1 | [state/](state/README.md) |
| `task_receipt` | 1 | [task_receipt/](task_receipt/README.md) |
| `tool` | 1 | [tool/](tool/README.md) |
| `winery project` | 1 | [winery_project/](winery_project/README.md) |
| `working_protocol_specification` | 1 | [working_protocol_specification/](working_protocol_specification/README.md) |
| `zoning designation` | 1 | [zoning_designation/](zoning_designation/README.md) |
