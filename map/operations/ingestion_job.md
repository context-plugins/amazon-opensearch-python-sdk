<!-- Generated file — do not edit; regenerated with the SDK. -->

# IngestionJob — operations

Accessor: `client.ingestion_job` · Source: `amazon_opensearch/apis/ingestion_job.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ingestion_job.cancel_ingestion_job

- **Route**: `POST /#CancelIngestionJob`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_ingestion_job(x_amz_target: XAmzTargetAmazonOpenSearchServiceIngestionJobApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelIngestionJobErrorBody]`
- **Error**: `CancelIngestionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonOpenSearchServiceIngestionJobApiOrStr` | `amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_ingestion_job_api.py` |
| `CancelIngestionJobErrorBody` | `amazon_opensearch/errors/cancel_ingestion_job_error.py` |

### client.ingestion_job.create_ingestion_job

- **Route**: `POST /#CreateIngestionJob`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ingestion_job(x_amz_target: XAmzTargetCreateIngestionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateIngestionJobErrorBody]`
- **Error**: `CreateIngestionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateIngestionJobOrStr` | `amazon_opensearch/models/enums/x_amz_target_create_ingestion_job.py` |
| `CreateIngestionJobErrorBody` | `amazon_opensearch/errors/create_ingestion_job_error.py` |

### client.ingestion_job.get_ingestion_job

- **Route**: `POST /#GetIngestionJob`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ingestion_job(x_amz_target: XAmzTargetGetIngestionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetIngestionJobErrorBody]`
- **Error**: `GetIngestionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetIngestionJobOrStr` | `amazon_opensearch/models/enums/x_amz_target_get_ingestion_job.py` |
| `GetIngestionJobErrorBody` | `amazon_opensearch/errors/get_ingestion_job_error.py` |

### client.ingestion_job.list_ingestion_jobs

- **Route**: `POST /#ListIngestionJobs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_ingestion_jobs(x_amz_target: XAmzTargetListIngestionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListIngestionJobsErrorBody]`
- **Error**: `ListIngestionJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListIngestionJobsOrStr` | `amazon_opensearch/models/enums/x_amz_target_list_ingestion_jobs.py` |
| `ListIngestionJobsErrorBody` | `amazon_opensearch/errors/list_ingestion_jobs_error.py` |

