import unittest
import app

class AppTestCase(unittest.TestCase):

    def setUp(self):
        app.app.testing = True
        self.app = app.app.test_client()

    def test_index_page(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Music Album Scraper', response.data)

    def test_search(self):
        response = self.app.post('/search', data=dict(
            artist='Queen',
            album='A Night at the Opera'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Scraped Album Data', response.data)
        self.assertIn(b'Queen', response.data)
        self.assertIn(b'A Night at the Opera', response.data)

    def test_download(self):
        # First, perform a search to populate latest_data
        self.app.post('/search', data=dict(
            artist='Led Zeppelin',
            album='Led Zeppelin IV'
        ))
        # Then, test the download
        response = self.app.get('/download')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'# Led Zeppelin - Led Zeppelin IV', response.data)
        self.assertEqual(response.headers['Content-Disposition'], 'attachment; filename=Led Zeppelin IV.md')

if __name__ == '__main__':
    unittest.main()
