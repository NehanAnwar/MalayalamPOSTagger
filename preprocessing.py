import random
import spacy
from spacy.tokens import DocBin

INPUT_FILE = "mal.txt"
TRAIN_OUTPUT = "train.spacy"
TEST_OUTPUT = "test.spacy"
TEST_RATIO = 0.15               # 85/15 train/test split

def sentence_generator(path):
    """Yield (words, tags) for each sentence without loading whole file."""
    words = []
    tags = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:  # end of sentence
                if words:
                    yield words, tags
                    words, tags = [], []
                continue

            parts = line.split()
            _, word, tag = parts
            words.append(word)
            tags.append(tag)

    if words:
        yield words, tags  # last sentence if no trailing newline


def convert_to_spacy(sentences, output_file):
    nlp = spacy.blank("ml")  # malayalam multilingual model
    doc_bin = DocBin()

    for words, tags in sentences:
        doc = nlp.make_doc(" ".join(words))
        for token, tag in zip(doc, tags):
            token.tag_ = tag
        doc_bin.add(doc)

    doc_bin.to_disk(output_file)
    print(f"Saved {output_file}")



train_data = []
test_data = []

print("Reading & splitting data...")

for words, tags in sentence_generator(INPUT_FILE):
    if random.random() < TEST_RATIO:
        test_data.append((words, tags))
    else:
        train_data.append((words, tags))

print(f"Train sentences: {len(train_data)}")
print(f"Test sentences: {len(test_data)}")

convert_to_spacy(train_data, TRAIN_OUTPUT)
convert_to_spacy(test_data, TEST_OUTPUT)
