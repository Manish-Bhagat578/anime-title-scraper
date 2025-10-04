import requests
import csv

url = "https://graphql.anilist.co"
query = '''
query {
  Page(perPage: 50) {
    media(type: ANIME, sort: POPULARITY_DESC) {
      title {
        romaji
        english
        native
      }
    }
  }
}
'''

response = requests.post(url, json={'query': query})
data = response.json()

# Extract titles
titles = [anime['title']['romaji'] for anime in data['data']['Page']['media']]

# Save to CSV
with open("anime_titles.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["title"])
    for t in titles:
        writer.writerow([t])

print("Saved", len(titles), "titles to anime_titles.csv")
