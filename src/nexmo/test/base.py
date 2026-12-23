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

import io
import json
import unittest

import appier

import nexmo


class BaseTest(unittest.TestCase):

    def setUp(self):
        self.api = nexmo.API(api_key="key", api_secret="secret")

    def test_basic(self):
        self.assertEqual(1 + 1, 2)

    def test_urls(self):
        self.assertEqual(self.api.base_url, "https://rest.nexmo.com/")
        self.assertEqual(self.api.messages_url, "https://api.nexmo.com/v1/")

        api = nexmo.API(messages_url="https://api-eu.nexmo.com/v1/")
        self.assertEqual(api.base_url, "https://rest.nexmo.com/")
        self.assertEqual(api.messages_url, "https://api-eu.nexmo.com/v1/")

    def test_handle_error(self):
        # the error has the reason given by the API, keeping its code and
        # the complete contents of the response
        data = dict(
            title="Unauthorized", detail="You did not provide correct credentials."
        )
        error = self._handle_error(401, json.dumps(data))
        self.assertEqual(error.code, 401)
        self.assertEqual(str(error), "[401] You did not provide correct credentials.")
        self.assertEqual(error.read_json(), data)

        # an error with no reason (eg: of a server that is not available) is
        # raised as it is
        for contents in ("{}", "[]", '"detail"', "unavailable", ""):
            error = self._handle_error(503, contents)
            self.assertEqual(error.code, 503)
            self.assertEqual(str(error), "[503] Problem in the HTTP request")

    def test_get_authorization(self):
        self.assertEqual(self.api.get_authorization(), "Basic a2V5OnNlY3JldA==")

    def _handle_error(self, code, contents):
        buffer = io.BytesIO(appier.legacy.bytes(contents, force=True))
        error = appier.HTTPError(buffer, code=code, extended=False)
        try:
            self.api.handle_error(error)
        except appier.HTTPError as exception:
            return exception
