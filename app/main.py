from utils.loader import load_text
from analyzer import analyze_text

text = load_text("../data/article.txt")

analyze_text(text)