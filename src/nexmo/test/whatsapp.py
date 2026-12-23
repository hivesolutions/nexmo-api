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

import nexmo


class WhatsappTest(unittest.TestCase):

    def setUp(self):
        self.api = nexmo.API(api_key="key", api_secret="secret")
        self.api.request = self._request
        self.requests = []

    def test_send_whatsapp(self):
        result = self.api.send_whatsapp(351220167355, "351912345678", "Hello World")

        self.assertEqual(result, dict(message_uuid="uuid"))
        _method, url, kwargs = self.requests[0]
        self.assertEqual(url, "https://api.nexmo.com/v1/messages")
        self.assertEqual(
            kwargs["data_j"],
            {
                "channel": "whatsapp",
                "message_type": "text",
                "from": "351220167355",
                "to": "351912345678",
                "text": "Hello World",
            },
        )

    def test_send_whatsapp_template(self):
        # the values of the template are sent as strings, by their order
        result = self.api.send_whatsapp_template(
            "351220167355",
            351912345678,
            "order_ready",
            "pt_PT",
            parameters=["BD-000001", 482913],
        )

        self.assertEqual(result, dict(message_uuid="uuid"))
        _method, _url, kwargs = self.requests[0]
        self.assertEqual(
            kwargs["data_j"],
            {
                "channel": "whatsapp",
                "message_type": "template",
                "from": "351220167355",
                "to": "351912345678",
                "template": dict(
                    name="order_ready", parameters=["BD-000001", "482913"]
                ),
                "whatsapp": dict(locale="pt_PT"),
            },
        )

        # a template with no values has none in its message
        self.api.send_whatsapp_template(
            "351220167355", "351912345678", "hello_world", "en_US"
        )

        _method, _url, kwargs = self.requests[1]
        self.assertEqual(kwargs["data_j"]["template"], dict(name="hello_world"))

    def test_send_whatsapp_failover(self):
        failover = [self.api.build_sms("Brand", "351912345678", "Hello World")]
        self.api.send_whatsapp(
            "351220167355", "351912345678", "Hello World", failover=failover
        )
        self.api.send_whatsapp_template(
            "351220167355",
            "351912345678",
            "order_ready",
            "pt_PT",
            failover=failover,
        )

        for _method, _url, kwargs in self.requests:
            self.assertEqual(kwargs["data_j"]["channel"], "whatsapp")
            self.assertEqual(kwargs["data_j"]["failover"], failover)

    def _request(self, method, url, **kwargs):
        self.requests.append((method, url, kwargs))
        return dict(message_uuid="uuid")
