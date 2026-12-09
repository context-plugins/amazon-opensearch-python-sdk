<!-- Generated file — do not edit; regenerated with the SDK. -->

# IngestionStream — operations

Accessor: `client.ingestion_stream` · Source: `amazon_opensearch/apis/ingestion_stream.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ingestion_stream.create_ingestion_stream

- **Route**: `POST /#CreateIngestionStream`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ingestion_stream(x_amz_target: XAmzTargetAmazonOpenSearchServiceIngestionStreamApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateIngestionStreamErrorBody]`
- **Error**: `CreateIngestionStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonOpenSearchServiceIngestionStreamApiOrStr` | `amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_ingestion_stream_api.py` |
| `CreateIngestionStreamErrorBody` | `amazon_opensearch/errors/create_ingestion_stream_error.py` |

### client.ingestion_stream.delete_ingestion_stream

- **Route**: `POST /#DeleteIngestionStream`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ingestion_stream(x_amz_target: XAmzTargetDeleteIngestionStreamOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteIngestionStreamErrorBody]`
- **Error**: `DeleteIngestionStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteIngestionStreamOrStr` | `amazon_opensearch/models/enums/x_amz_target_delete_ingestion_stream.py` |
| `DeleteIngestionStreamErrorBody` | `amazon_opensearch/errors/delete_ingestion_stream_error.py` |

### client.ingestion_stream.get_ingestion_stream

- **Route**: `POST /#GetIngestionStream`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ingestion_stream(x_amz_target: XAmzTargetGetIngestionStreamOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetIngestionStreamErrorBody]`
- **Error**: `GetIngestionStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetIngestionStreamOrStr` | `amazon_opensearch/models/enums/x_amz_target_get_ingestion_stream.py` |
| `GetIngestionStreamErrorBody` | `amazon_opensearch/errors/get_ingestion_stream_error.py` |

### client.ingestion_stream.list_ingestion_streams

- **Route**: `POST /#ListIngestionStreams`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_ingestion_streams(x_amz_target: XAmzTargetListIngestionStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListIngestionStreamsErrorBody]`
- **Error**: `ListIngestionStreamsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListIngestionStreamsOrStr` | `amazon_opensearch/models/enums/x_amz_target_list_ingestion_streams.py` |
| `ListIngestionStreamsErrorBody` | `amazon_opensearch/errors/list_ingestion_streams_error.py` |

