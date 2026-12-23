# [Nexmo API](http://nexmo-api.hive.pt)

Nexmo API client written in Python.

## Configuration

| Name                 | Type  | Description                                                                  |
| -------------------- | ----- | ---------------------------------------------------------------------------- |
| **NEXMO_API_KEY**    | `str` | The Nexmo identifier to make API requests (defaults to `None`).              |
| **NEXMO_API_SECRET** | `str` | The secret key to be used to authenticate API requests (defaults to `None`). |

## Usage

```python
import nexmo

api = nexmo.API(api_key="key", api_secret="secret")
api.send_sms("Brand", "351912345678", "Hello World")
```

The SMS are sent through the [Messages API](https://developer.vonage.com/en/messages/overview) of Vonage, with the same key and secret of the older SMS API. A message that is refused raises an `appier.HTTPError` with the reason. For the delivery reports to be sent to the webhook of the Messages API the account has to use it as its default API for SMS, in the API settings of the dashboard, otherwise they keep being sent to the one of the SMS API.

## License

Nexmo API is currently licensed under the [Apache License, Version 2.0](http://www.apache.org/licenses/).

## Build Automation

[![Build Status](https://github.com/hivesolutions/nexmo-api/workflows/Main%20Workflow/badge.svg)](https://github.com/hivesolutions/nexmo-api/actions)
[![Coverage Status](https://coveralls.io/repos/hivesolutions/nexmo-api/badge.svg?branch=master)](https://coveralls.io/r/hivesolutions/nexmo-api?branch=master)
[![PyPi Status](https://img.shields.io/pypi/v/nexmo-api.svg)](https://pypi.python.org/pypi/nexmo-api)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](https://www.apache.org/licenses/)
