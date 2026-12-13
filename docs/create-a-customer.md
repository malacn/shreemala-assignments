# Create a Customer

Use this endpoint to create one customer record. To create many customers in one call, use the [Bulk Create Customers](/v1/customers/bulk) endpoint instead.

`POST /v1/customers`

**Base URL:** `https://api.acmecrm.example.com`

## Authentication

Requests use OAuth 2.0 Client Credentials. The access token must carry scope `crm.customers.write`, and the integration user must hold one of these roles:

* CRM Administrator
* Sales Operations

**Rate limit:** 100 requests per minute per integration client. A rate-limited response includes a `Retry-After` header where applicable.

See [Authentication](/authentication) for the token request flow and token expiry. See [Rate limits](/rate-limits) for backoff behavior.

=== "cURL"

    ```bash
    curl -X POST https://api.acmecrm.example.com/v1/customers \
      -H "Authorization: Bearer <access_token>" \
      -H "Content-Type: application/json" \
      -H "Accept: application/json" \
      -d '{
        "firstName": "Aarav",
        "lastName": "Mehta",
        "email": "aarav.mehta@example.com",
        "phone": "+91 98765 43210",
        "companyName": "Northstar Technologies",
        "jobTitle": "Product Manager",
        "source": "Referral",
        "externalId": "NS-10027",
        "consentToContact": true
      }'
    ```

=== "Python"

    ```python
    import requests

    url = "https://api.acmecrm.example.com/v1/customers"
    headers = {
        "Authorization": "Bearer <access_token>",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    payload = {
        "firstName": "Aarav",
        "lastName": "Mehta",
        "email": "aarav.mehta@example.com",
        "phone": "+91 98765 43210",
        "companyName": "Northstar Technologies",
        "jobTitle": "Product Manager",
        "source": "Referral",
        "externalId": "NS-10027",
        "consentToContact": True,
    }
    response = requests.post(url, json=payload, headers=headers)
    ```

=== "JavaScript / Node.js"

    ```javascript
    const url = "https://api.acmecrm.example.com/v1/customers";
    const payload = {
      firstName: "Aarav",
      lastName: "Mehta",
      email: "aarav.mehta@example.com",
      phone: "+91 98765 43210",
      companyName: "Northstar Technologies",
      jobTitle: "Product Manager",
      source: "Referral",
      externalId: "NS-10027",
      consentToContact: true,
    };

    const response = await fetch(url, {
      method: "POST",
      headers: {
        "Authorization": "Bearer <access_token>",
        "Content-Type": "application/json",
        "Accept": "application/json",
      },
      body: JSON.stringify(payload),
    });
    console.log(response.status, await response.json());
    ```

**Success**

```json
{
  "customerId": "cus_8f12a9c3",
  "status": "created",
  "createdAt": "2026-11-30T10:15:30Z",
  "email": "aarav.mehta@example.com"
}
```

**Failure**

```json
{
  "error": "VALIDATION_ERROR",
  "message": "The request contains invalid fields.",
  "details": [{ "field": "source", "reason": "Unsupported value." }],
  "requestId": "req_abc123"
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

This endpoint has no query parameters. Supply customer fields in the JSON body.

## Body Parameters

Send a JSON object that holds the customer fields.

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `firstName` | string | Yes | The given name. 1–100 characters. |
| `lastName` | string | Yes | The family name. 1–100 characters. |
| `email` | string | Yes | The primary email. Valid email format, maximum 254 characters. The API uses this field for duplicate detection. |
| `phone` | string | No | The phone number. 7–20 characters. Allowed characters: digits, `+`, spaces, hyphens, and parentheses. |
| `companyName` | string | No | The company name. Maximum 150 characters. |
| `jobTitle` | string | No | The job title. Maximum 100 characters. |
| `source` | string | Yes | The record source. Possible values: `Website`, `Referral`, `Campaign`, `Event`, `Partner`, `Other`. |
| `externalId` | string | No | The caller identifier. Maximum 64 characters. When supplied, the value must be unique for the submitting integration. May also identify integration-created records. |
| `consentToContact` | boolean | Yes | The contact consent indicator. `true` or `false`. |

!!! note "Duplicate handling"
    The API uses `email` as the primary matching field. When a customer with the same email already exists, the API returns `409 DUPLICATE_CUSTOMER` and creates no record. This endpoint only creates customers; it does not update existing records.

!!! info "Transport"
    HTTPS is required. XML is not supported. Dates and times use ISO 8601 UTC. See [API conventions](/conventions).

## Response Parameters

The API returns **201 Created** with a JSON body that contains the created customer record.

| Field | Type | Description |
| :--- | :--- | :--- |
| `customerId` | string | The unique identifier of the newly created customer. |
| `status` | string | The outcome of the request. Example value: `created`. |
| `createdAt` | string | The creation time, in ISO 8601 UTC. |
| `email` | string | The email of the created customer. |

## Errors

??? note "The request contains invalid fields."

    **Code:** `400` `VALIDATION_ERROR`

    A required field is missing, or a field value fails validation. The `details` array names the offending field and the reason.

    **Solution:** Read the `details` array, correct the field, and resend the request. Do not retry unchanged.

??? note "Token missing, expired or invalid."

    **Code:** `401` `UNAUTHENTICATED`

    The `Authorization` header is missing, or the access token has expired or is invalid.

    **Solution:** Obtain a new access token and resend the request.

??? note "Scope or role insufficient."

    **Code:** `403` `INSUFFICIENT_PERMISSION`

    The access token lacks scope `crm.customers.write`, or the integration user does not hold an allowed role.

    **Solution:** Confirm the token carries scope `crm.customers.write` and the integration user holds CRM Administrator or Sales Operations.

??? note "A customer with the same email already exists. No record is created."

    **Code:** `409` `DUPLICATE_CUSTOMER`

    A customer record with the same email already exists. The API creates no record.

    **Solution:** Use the customer search API to locate the existing record, then update that record instead of creating a new one.

??? note "Rate limit exceeded."

    **Code:** `429` `RATE_LIMIT_EXCEEDED`

    The integration client exceeded 100 requests per minute.

    **Solution:** Wait as the `Retry-After` header indicates (where provided), then retry. See [Rate limits](/rate-limits).

??? note "Unexpected error."

    **Code:** `500` `INTERNAL_ERROR`

    The server hit an unexpected error.

    **Solution:** Quote the `requestId` when raising a support query.

!!! tip "Troubleshooting"
    Send `X-Request-Id` to correlate calls. Log it, or the `requestId` returned in the response, for troubleshooting.