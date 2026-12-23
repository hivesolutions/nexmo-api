#!/usr/bin/python
# -*- coding: utf-8 -*-

# Hive Nexmo API
# Copyright (c) 2008-2024 Hive Solutions Lda.
#
# This file is part of Hive Nexmo API.
#
# Hive Nexmo API is free software: you can redistribute it and/or modify
# it under the terms of the Apache License as published by the Apache
# Foundation, either version 2.0 of the License, or (at your option) any
# later version.
#
# Hive Nexmo API is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# Apache License for more details.
#
# You should have received a copy of the Apache License along with
# Hive Nexmo API. If not, see <http://www.apache.org/licenses/>.

__author__ = "João Magalhães <joamag@hive.pt>"
""" The author(s) of the module """

__copyright__ = "Copyright (c) 2008-2024 Hive Solutions Lda."
""" The copyright for the module """

__license__ = "Apache License, Version 2.0"
""" The license for the module """

import unittest

import appier

import nexmo


class MessagesTest(unittest.TestCase):

    def setUp(self):
        self.api = nexmo.API(api_key="key", api_secret="secret")
        self.api.request = self._request
        self.requests = []

    def test_send_message(self):
        message = {
            "channel": "whatsapp",
            "message_type": "custom",
            "from": "351220167355",
            "to": "351912345678",
            "custom": dict(type="template", template=dict(name="order_ready")),
        }
        result = self.api.send_message(message)

        self.assertEqual(result, dict(message_uuid="uuid"))
        self.assertEqual(len(self.requests), 1)
        method, url, kwargs = self.requests[0]
        self.assertEqual(method, appier.http.post)
        self.assertEqual(url, "https://api.nexmo.com/v1/messages")
        self.assertEqual(kwargs["data_j"], message)

        # the credentials are only sent in the header, never in the URL
        self.assertEqual(
            kwargs["headers"], dict(Authorization="Basic a2V5OnNlY3JldA==")
        )
        self.assertEqual(len(kwargs["params"]), 0)

    def test_send_message_failover(self):
        message = self.api.build_sms("Brand", "351912345678", "Hello World")
        failover = [self.api.build_sms("Other", "351912345678", "Hello World")]
        self.api.send_message(message, failover=failover)
        self.api.send_message(message, failover=[])

        # the failover is part of the message that is sent, the provided one
        # being left as it was, as it may be used again
        _method, _url, kwargs = self.requests[0]
        self.assertEqual(kwargs["data_j"], dict(message, failover=failover))
        self.assertEqual(kwargs["data_j"]["failover"][0]["from"], "Other")
        self.assertNotIn("failover", message)

        _method, _url, kwargs = self.requests[1]
        self.assertEqual(kwargs["data_j"], message)

    def _request(self, method, url, **kwargs):
        self.requests.append((method, url, kwargs))
        return dict(message_uuid="uuid")
