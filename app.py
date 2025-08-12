from flask import Flask, render_template, request, make_response
from scraper import scrape_album_data

app = Flask(__name__)

# To store the latest scraped data
latest_data = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    global latest_data
    artist = request.form['artist']
    album = request.form['album']
    latest_data = scrape_album_data(artist, album)
    return render_template('result.html', data=latest_data)

@app.route('/download')
def download():
    global latest_data
    if latest_data:
        markdown_content = f"# {latest_data['artist']} - {latest_data['album']}\n\n{latest_data['info']}"
        response = make_response(markdown_content)
        response.headers['Content-Disposition'] = f"attachment; filename={latest_data['album']}.md"
        response.headers['Content-type'] = 'text/markdown'
        return response
    return "No data to download.", 404

if __name__ == '__main__':
    app.run(debug=True)
