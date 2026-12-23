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


class MessagesAPI(object):

    def send_message(self, message, failover=None):
        """
        Sends a message of any channel through the Messages API of Vonage
        (Nexmo), raising an error in case it's refused.

        A message that is accepted may still not be delivered, which is
        only known through the status that Vonage sends to the webhook.

        :type message: Dictionary
        :param message: The complete message, as expected by the API (eg:
        a WhatsApp template with buttons, of the `custom` type).
        :type failover: List
        :param failover: The messages to be sent (by their order) in case
        the previous one is rejected (eg: an SMS for the customers with no
        WhatsApp), which doesn't include one that is just not delivered.
        :rtype: Dictionary
        :return: The identifier of the message (`message_uuid`), together
        with the one of the sequence (`workflow_id`) if it has a failover.
        """

        url = self.messages_url + "messages"
        message = dict(message, failover=failover) if failover else message
        contents = self.post(url, data_j=message, basic=True)
        return contents
