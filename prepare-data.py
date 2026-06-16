import pandas as pd

fake = pd.read_csv(
    r"C:\Users\USER\.cache\kagglehub\datasets\clmentbisaillon\fake-and-real-news-dataset\versions\1\Fake.csv"
)

real = pd.read_csv(
    r"C:\Users\USER\.cache\kagglehub\datasets\clmentbisaillon\fake-and-real-news-dataset\versions\1\True.csv"
)

fake["label"] = "FAKE"
real["label"] = "REAL"

news = pd.concat([fake, real], ignore_index=True)

news = news[["title", "text", "label"]]

print(news.shape)

news.to_csv("data/news.csv", index=False)

print("Dataset saved to data/news.csv")
