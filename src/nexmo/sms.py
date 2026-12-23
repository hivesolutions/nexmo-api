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


class SmsAPI(object):

    def send_sms(self, sender, receiver, text):
        """
        Sends an SMS through the Messages API of Vonage (Nexmo), raising
        an error in case it's refused (eg: wrong credentials).

        An SMS that is accepted may still not be delivered, which is only
        known through the status that Vonage sends to the webhook.

        :type sender: String
        :param sender: The phone number or the name (eg: the one of the
        brand) that is shown as the sender of the message.
        :type receiver: String
        :param receiver: The phone number that receives the message, its
        digits including the dial prefix (eg: `351912345678`).
        :type text: String
        :param text: The text of the message.
        :rtype: Dictionary
        :return: The identifier of the message (`message_uuid`).
        """

        return self.send_message(self.build_sms(sender, receiver, text))

    def build_sms(self, sender, receiver, text):
        """
        Builds the message of an SMS without sending it, to be used as the
        failover of another one (eg: a WhatsApp message).

        :type sender: String
        :param sender: The phone number or the name that is shown as the
        sender of the message.
        :type receiver: String
        :param receiver: The phone number that receives the message.
        :type text: String
        :param text: The text of the message.
        :rtype: Dictionary
        :return: The message, as expected by the Messages API.
        """

        # uses the numbers always as strings, the type expected by the API,
        # as they may be provided as integers (eg: by a configuration)
        return {
            "channel": "sms",
            "message_type": "text",
            "from": "%s" % sender,
            "to": "%s" % receiver,
            "text": text,
        }
