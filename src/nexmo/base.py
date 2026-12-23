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

import base64

import appier

from . import sms
from . import account
from . import messages
from . import whatsapp

BASE_URL = "https://rest.nexmo.com/"
""" The default base URL to be used when no other
base URL value is provided to the constructor """

MESSAGES_URL = "https://api.nexmo.com/v1/"
""" The default base URL of the Messages API, the one
that sends the messages (SMS and WhatsApp), used when no
other value is provided to the constructor """


class API(
    appier.API,
    sms.SmsAPI,
    account.AccountAPI,
    messages.MessagesAPI,
    whatsapp.WhatsappAPI,
):

    def __init__(self, *args, **kwargs):
        appier.API.__init__(self, *args, **kwargs)
        self.api_key = appier.conf("NEXMO_API_KEY", None)
        self.api_secret = appier.conf("NEXMO_API_SECRET", None)
        self.base_url = kwargs.get("base_url", BASE_URL)
        self.messages_url = kwargs.get("messages_url", MESSAGES_URL)
        self.api_key = kwargs.get("api_key", self.api_key)
        self.api_secret = kwargs.get("api_secret", self.api_secret)

    def build(
        self,
        method,
        url,
        data=None,
        data_j=None,
        data_m=None,
        headers=None,
        params=None,
        mime=None,
        kwargs=None,
    ):
        appier.API.build(self, method, url, headers, kwargs)

        # the Messages API receives the credentials in a header, not
        # accepting them as parameters as the other ones do
        if kwargs.pop("basic", False):
            headers["Authorization"] = self.get_authorization()
            return

        kwargs["api_key"] = self.api_key
        kwargs["api_secret"] = self.api_secret

    def handle_error(self, error):
        # includes the reason given by the API (eg: invalid sender) in the
        # message of the error, that otherwise has only its (HTTP) code, keeping
        # the contents of the response, as they may be read only once
        data = error.read_json()
        detail = data.get("detail", None) if isinstance(data, dict) else None
        if not detail:
            raise error
        buffer = appier.legacy.BytesIO(error.read())
        raise appier.HTTPError(buffer, code=error.code, message=detail, extended=False)

    def get_authorization(self):
        payload = "%s:%s" % (self.api_key, self.api_secret)
        payload = appier.legacy.bytes(payload)
        authorization = base64.b64encode(payload)
        authorization = appier.legacy.str(authorization)
        return "Basic %s" % authorization
