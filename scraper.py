import requests
from bs4 import BeautifulSoup

def scrape_album_data(artist, album):
    """
    Scrapes album data from Wikipedia.
    """
    search_url = f"https://en.wikipedia.org/wiki/{album}"

    try:
        response = requests.get(search_url)

        if response.status_code == 404:
            return {
                'artist': artist,
                'album': album,
                'info': f"Could not find information for the album '{album}' by '{artist}' on Wikipedia."
            }

        response.raise_for_status()  # Raise an exception for other bad status codes

        soup = BeautifulSoup(response.text, 'html.parser')

        infobox = soup.find('table', {'class': 'infobox'})

        if not infobox:
            return {
                'artist': artist,
                'album': album,
                'info': f"Could not find information for the album '{album}' by '{artist}' on Wikipedia."
            }

        album_info = []
        # Add the album name and artist from the top of the infobox
        album_header = infobox.find('th', {'class': 'infobox-above'})
        if album_header:
            album_info.append(album_header.text.strip())

        artist_header = infobox.find('td', {'class': 'infobox-below'})
        if artist_header:
            album_info.append(artist_header.text.strip())

        for row in infobox.find_all('tr'):
            header = row.find('th')
            data = row.find('td')
            if header and data:
                album_info.append(f"{header.text.strip()}: {data.text.strip()}")

        return {
            'artist': artist,
            'album': album,
            'info': '\n'.join(album_info)
        }

    except requests.exceptions.RequestException as e:
        return {
            'artist': artist,
            'album': album,
            'info': f"An error occurred while trying to fetch data from Wikipedia: {e}"
        }
