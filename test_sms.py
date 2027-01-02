"""Tests for sms.py. Twilio's network call is replaced, so no text is ever sent."""

import json
import os
import unittest
from unittest.mock import patch

from twilio.base.exceptions import TwilioRestException
from twilio.http.response import Response

from sms import Twilio

ACCOUNT = {'TWILIO_ACCOUNT_SID': 'test-account', 'TWILIO_AUTH_TOKEN': 'test-token'}


class SendMessageTest(unittest.TestCase):
    def setUp(self):
        env = patch.dict(os.environ, ACCOUNT)
        env.start()
        self.addCleanup(env.stop)
        request = patch('twilio.http.http_client.TwilioHttpClient.request')
        self.request = request.start()
        self.addCleanup(request.stop)

    def send(self):
        return Twilio().send_message('111-111-1111', 'West Broadway Farmers Market', '3 PM', '7 PM')

    def test_sends_one_text_and_returns_its_id(self):
        self.request.return_value = Response(201, json.dumps({'sid': 'test-message'}))

        self.assertEqual(self.send(), 'test-message')

        self.request.assert_called_once()
        method, url = self.request.call_args.args[:2]
        sent = self.request.call_args.kwargs
        self.assertEqual(method, 'POST')
        self.assertIn('/Accounts/test-account/Messages.json', url)
        self.assertEqual(sent['auth'], ('test-account', 'test-token'))
        self.assertEqual(sent['data']['To'], '111-111-1111')
        self.assertEqual(
            sent['data']['Body'],
            'Great news! West Broadway Farmers Market is open from 3 PM to 7 PM.',
        )

    def test_a_refused_text_raises_an_error(self):
        self.request.return_value = Response(400, json.dumps({'code': 21211, 'message': 'Invalid number'}))

        with self.assertRaises(TwilioRestException):
            self.send()

    def test_needs_the_twilio_account_settings(self):
        del os.environ['TWILIO_AUTH_TOKEN']

        with self.assertRaises(KeyError):
            Twilio()
        self.request.assert_not_called()


if __name__ == '__main__':
    unittest.main()
