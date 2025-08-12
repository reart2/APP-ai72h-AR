import unittest
from scraper import scrape_album_data

class TestScraper(unittest.TestCase):

    def test_scrape_album_data_success(self):
        # Test with a known album
        data = scrape_album_data("Pink Floyd", "The Dark Side of the Moon")
        self.assertEqual(data['artist'], "Pink Floyd")
        self.assertEqual(data['album'], "The Dark Side of the Moon")
        self.assertIn("Progressive rock", data['info'])

    def test_scrape_album_data_not_found(self):
        # Test with an album that doesn't exist
        data = scrape_album_data("NonExistentArtist", "NonExistentAlbum")
        self.assertEqual(data['artist'], "NonExistentArtist")
        self.assertEqual(data['album'], "NonExistentAlbum")
        self.assertIn("Could not find information", data['info'])

if __name__ == '__main__':
    unittest.main()
