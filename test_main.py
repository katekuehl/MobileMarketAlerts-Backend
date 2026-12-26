import unittest

import main
from data import events_data, mock_users_data, providers_data, service_types_data


class MainTest(unittest.TestCase):
    def test_api_answers(self):
        response = main.app.test_client().get('/api')
        self.assertEqual(response.status_code, 200)

    def test_sample_data_is_loaded(self):
        with main.app.app_context():
            for model, rows in [
                (main.Users, mock_users_data),
                (main.Service_types, service_types_data),
                (main.Providers, providers_data),
                (main.Events, events_data),
            ]:
                with self.subTest(model=model.__name__):
                    self.assertEqual(model.query.count(), len(rows))


if __name__ == '__main__':
    unittest.main()
