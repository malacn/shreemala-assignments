# Create Customers in Bulk

Creates up to 500 customer records in a single request. Use this endpoint for imports and batch uploads; to add a single customer, use the [Create a Customer](/v1/customers) endpoint instead.

`POST /v1/customers/bulk`

**Base URL:** `https://api.acmecrm.example.com`

## Authentication

Requests use OAuth 2.0 Client Credentials. The access token must carry scope `crm.customers.bulk.write`, and the integration user must hold one of these roles:

* CRM Administrator
* Sales Operations

**Rate limit:** 10 requests per minute per integration client. A rate-limited response includes a `Retry-After` header where applicable.

See [Authentication](/authentication) for the token request flow and token expiry. See [Rate limits](/rate-limits) for backoff behavior.

=== "cURL"

    ```bash
    curl -X POST "https://api.acmecrm.example.com/v1/customers/bulk?continueOnError=true" \
      -H "Authorization: Bearer <access_token>" \
      -H "Content-Type: application/json" \
      -H "Accept: application/json" \
      -d '{
        "customers": [
          {
            "firstName": "Aarav",
            "lastName": "Mehta",
            "email": "aarav.mehta@example.com",
            "phone": "+91 98765 43210",
            "companyName": "Northstar Technologies",
            "jobTitle": "Product Manager",
            "source": "Referral",
            "externalId": "NS-10027",
            "consentToContact": true
          },
          {
            "firstName": "Mira",
            "lastName": "Rao",
            "email": "mira.rao@example.com",
            "companyName": "Bluefin Labs",
            "source": "Event",
            "externalId": "BF-2041",
            "consentToContact": false
          }
        ]
      }'
    ```

=== "Python"

    ```python
    import requests

    url = "https://api.acmecrm.example.com/v1/customers/bulk"
    params = {"continueOnError": "true"}
    headers = {
        "Authorization": "Bearer <access_token>",
        "Content-Type": "application/json",
    }
    payload = {
        "customers": [
            {
                "firstName": "Mira",
                "lastName": "Rao",
                "email": "mira.rao@example.com",
                "source": "Event",
                "consentToContact": False,
            }
        ]
    }
    response = requests.post(url, params=params, json=payload, headers=headers)
    print(response.status_code, response.json())
    ```

=== "JavaScript / Node.js"

    ```javascript
    const url = "https://api.acmecrm.example.com/v1/customers/bulk?continueOnError=true";
    const payload = {
      customers: [
        {
          firstName: "Mira",
          lastName: "Rao",
          email: "mira.rao@example.com",
          source: "Event",
          consentToContact: false,
        },
      ],
    };

    const response = await fetch(url, {
      method: "POST",
      headers: {
        "Authorization": "Bearer <access_token>",
        "Content-Type": "application/json",
      },
      body: JSON.stringify(payload),
    });
    console.log(response.status, await response.json());
    ```

**Success** — every record created

```json
{
  "batchId": "batch_71ac2d",
  "status": "completed",
  "totalRecords": 2,
  "created": 2,
  "failed": 0,
  "results": [
    { "index": 0, "status": "created", "customerId": "cus_8f12a9c3" },
    { "index": 1, "status": "created", "customerId": "cus_9d77b2e1" }
  ]
}
```

**Failure** — some records rejected, still `200 OK`

```json
{
  "batchId": "batch_71ac2d",
  "status": "completed_with_errors",
  "totalRecords": 3,
  "created": 2,
  "failed": 1,
  "results": [
    { "index": 0, "status": "created", "customerId": "cus_8f12a9c3" },
    { "index": 1, "status": "failed", "error": "VALIDATION_ERROR", "message": "Invalid email." },
    { "index": 2, "status": "created", "customerId": "cus_9d77b2e1" }
  ]
}
```

## Headers

| Header | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `Authorization` | string | Yes | The Bearer access token. Format: `Bearer <access_token>`. |
| `Content-Type` | string | Yes | Set to `application/json`. |
| `Accept` | string | Recommended | Set to `application/json`. |
| `X-Request-Id` | string | No | The caller correlation ID. The API generates a value if you omit this header. |
| `X-Client-Name` | string | No | The integration name. The API uses this value for audit records. |

## Path Parameters

This endpoint has no path parameters.

## Query Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `validateOnly` | boolean | No | The default value is `false`. When `true`, the API validates the data and returns validation results without creating records. |
| `continueOnError` | boolean | No | The default value is `true`. When `true`, the API processes valid items and reports each invalid item individually. When `false`, processing stops at the first validation failure. |

## Body Parameters

The request body is an object containing a `customers` array. Each array item follows the Customer data model.

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `customers` | array | Yes | The list of Customer objects to create. At least 1 and at most 500 items. |
| `customers[].firstName` | string | Yes | The given name. 1–100 characters. |
| `customers[].lastName` | string | Yes | The family name. 1–200 characters. |
| `customers[].email` | string | Yes | The primary email. Valid email format, maximum 254 characters. The API uses this field for duplicate detection. |
| `customers[].phone` | string | No | The phone number. 7–20 characters. Allowed characters: digits, `+`, spaces, hyphens, and parentheses. |
| `customers[].companyName` | string | No | The company name. Maximum 150 characters. |
| `customers[].jobTitle` | string | No | The job title. Maximum 100 characters. |
| `customers[].source` | string | Yes | The record source. Possible values: `Website`, `Referral`, `Campaign`, `Event`, `Partner`, `Other`. |
| `customers[].externalId` | string | No | The caller identifier. Maximum 64 characters. May also identify integration-created records. |
| `customers[].consentToContact` | boolean | Yes | The contact consent indicator. `true` or `false`. |

!!! note "Duplicate handling"
    The API detects duplicates within the batch by `email` and rejects the later occurrence. This endpoint does not update existing CRM records.

!!! warning "Ordering"
    The API does not guarantee ordering across separate bulk requests.

!!! info "Transport"
    HTTPS is required. XML is not supported. See [API conventions](/conventions).

## Response Parameters

| Field | Type | Description |
| :--- | :--- | :--- |
| `batchId` | string | The identifier of the batch. |
| `status` | string | The batch outcome. Possible values: `completed`, `completed_with_errors`. |
| `totalRecords` | integer | The number of records submitted. |
| `created` | integer | The number of records created. |
| `failed` | integer | The number of records that failed. |
| `results` | array | One result per submitted array index. |
| `results[].index` | integer | The position of the record in the submitted `customers` array. |
| `results[].status` | string | Possible values: `created`, `failed`. |
| `results[].customerId` | string | The ID of the created customer. Present when `status` is `created`. |
| `results[].error` | string | The error code. Present when `status` is `failed`. Example value: `VALIDATION_ERROR`. |
| `results[].message` | string | The human-readable reason. Present when `status` is `failed`. Example value: `Invalid email.` |

!!! warning "`200 OK` does not mean every record succeeded"
    The API returns `200 OK` when the batch is processed, even if some records fail. Read `status`, `failed`, and each `results[]` entry to identify the records that need fixing.

## Errors

These are request-level errors. The API reports problems with individual records inside `results` with a `200 OK` response.

??? note "The batch structure or a batch-level field is invalid."

    **Code:** `400` `BULK_VALIDATION_ERROR`

    The batch structure or a batch-level field fails validation, for example an empty `customers` array.

    **Solution:** Fix the batch structure, for example by sending a non-empty `customers` array, and resend the request. Do not retry unchanged.

??? note "The token is missing, expired, or invalid."

    **Code:** `401` `UNAUTHENTICATED`

    The `Authorization` header is missing, or the access token has expired or is invalid.

    **Solution:** Obtain a new access token and resend the request.

??? note "The scope or role is insufficient."

    **Code:** `403` `INSUFFICIENT_PERMISSION`

    The access token lacks scope `crm.customers.bulk.write`, or the integration user does not hold an allowed role.

    **Solution:** Confirm the token carries scope `crm.customers.bulk.write` and the integration user holds CRM Administrator or Sales Operations.

??? note "The payload exceeds the permitted size."

    **Code:** `413` `PAYLOAD_TOO_LARGE`

    The request body exceeds the permitted size.

    **Solution:** Reduce the payload size and resend the request.

??? note "The rate limit is exceeded."

    **Code:** `429` `RATE_LIMIT_EXCEEDED`

    The integration client exceeded 10 requests per minute.

    **Solution:** Wait as the `Retry-After` header indicates (where provided), then retry. See [Rate limits](/rate-limits).

??? note "An unexpected server error occurred."

    **Code:** `500` `INTERNAL_ERROR`

    The server hit an unexpected error.

    **Solution:** Quote the `requestId` when raising a support query.

!!! note "Per-record failure format"
    Per-record failures appear inside `results` with a `200 OK`:

    ```json
    { "index": 1, "status": "failed", "error": "VALIDATION_ERROR", "message": "Invalid email." }
    ```

!!! tip "Troubleshooting"
    Log the `X-Request-Id` header (or the `requestId` in the response) and the `batchId` for troubleshooting.