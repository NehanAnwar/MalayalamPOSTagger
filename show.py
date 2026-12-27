import spacy

nlp = spacy.load("output/model-best")

with open('showtest.txt','r') as f:
    doc = nlp(f.read())

for token in doc:
    print(f'Token: {token.text}\t Tag: {token.tag_}')