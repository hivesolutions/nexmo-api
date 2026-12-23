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


class WhatsappAPI(object):

    def send_whatsapp(self, sender, receiver, text, failover=None):
        """
        Sends a WhatsApp message with a free text, that WhatsApp accepts
        only in the 24 hours after the last message of the receiver, any
        other one having to use a template.

        :type sender: String
        :param sender: The number of the WhatsApp Business account, its
        digits including the dial prefix (eg: `351220167355`).
        :type receiver: String
        :param receiver: The phone number that receives the message, its
        digits including the dial prefix (eg: `351912345678`).
        :type text: String
        :param text: The text of the message.
        :type failover: List
        :param failover: The messages to be sent in case this one is
        rejected, as in `send_message`.
        :rtype: Dictionary
        :return: The identifier of the message (`message_uuid`).
        """

        message = self._build_whatsapp("text", sender, receiver, text=text)
        return self.send_message(message, failover=failover)

    def send_whatsapp_template(
        self, sender, receiver, name, locale, parameters=None, failover=None
    ):
        """
        Sends a WhatsApp message from a template approved by Meta, the
        only kind of message that may start a conversation (eg: to notify
        that an order is ready).

        A template with buttons has to be sent with `send_message`, as a
        message of the `custom` type.

        :type sender: String
        :param sender: The number of the WhatsApp Business account, its
        digits including the dial prefix (eg: `351220167355`).
        :type receiver: String
        :param receiver: The phone number that receives the message, its
        digits including the dial prefix (eg: `351912345678`).
        :type name: String
        :param name: The name of the template.
        :type locale: String
        :param locale: The language of the template (eg: `pt_PT`).
        :type parameters: List
        :param parameters: The values of the template, the first one being
        used for `{{1}}`, the second one for `{{2}}` and so on.
        :type failover: List
        :param failover: The messages to be sent in case this one is
        rejected, as in `send_message`.
        :rtype: Dictionary
        :return: The identifier of the message (`message_uuid`).
        """

        template = dict(name=name)
        if parameters:
            template["parameters"] = ["%s" % parameter for parameter in parameters]
        message = self._build_whatsapp(
            "template",
            sender,
            receiver,
            template=template,
            whatsapp=dict(locale=locale),
        )
        return self.send_message(message, failover=failover)

    def _build_whatsapp(self, message_type, sender, receiver, **kwargs):
        message = {
            "channel": "whatsapp",
            "message_type": message_type,
            "from": "%s" % sender,
            "to": "%s" % receiver,
        }
        message.update(kwargs)
        return message
