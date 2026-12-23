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


class SmsTest(unittest.TestCase):

    def setUp(self):
        self.api = nexmo.API(api_key="key", api_secret="secret")
        self.api.request = self._request
        self.requests = []

    def test_send_sms(self):
        result = self.api.send_sms("Brand", "351912345678", "Hello World")

        self.assertEqual(result, dict(message_uuid="uuid"))
        self.assertEqual(len(self.requests), 1)
        method, url, kwargs = self.requests[0]
        self.assertEqual(method, appier.http.post)
        self.assertEqual(url, "https://api.nexmo.com/v1/messages")
        self.assertEqual(
            kwargs["data_j"],
            {
                "channel": "sms",
                "message_type": "text",
                "from": "Brand",
                "to": "351912345678",
                "text": "Hello World",
            },
        )

        # the credentials are only sent in the header, never in the URL
        self.assertEqual(
            kwargs["headers"], dict(Authorization="Basic a2V5OnNlY3JldA==")
        )
        self.assertEqual(len(kwargs["params"]), 0)

        # the numbers provided as integers are sent as strings
        self.api.send_sms(351220167355, 351912345678, "Hello World")

        _method, _url, kwargs = self.requests[1]
        self.assertEqual(kwargs["data_j"]["from"], "351220167355")
        self.assertEqual(kwargs["data_j"]["to"], "351912345678")

    def test_build_sms(self):
        result = self.api.build_sms("Brand", 351912345678, "Hello World")

        self.assertEqual(
            result,
            {
                "channel": "sms",
                "message_type": "text",
                "from": "Brand",
                "to": "351912345678",
                "text": "Hello World",
            },
        )
        self.assertEqual(self.requests, [])

    def _request(self, method, url, **kwargs):
        self.requests.append((method, url, kwargs))
        return dict(message_uuid="uuid")
