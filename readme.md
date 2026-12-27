# Malayalam POS Tagger

## Design Decisions
I decided to use spaCy as my framework and made a POS Tagger for Malayalam

I mainly chose Malayalam because I have a 2nd language understanding of the language, spaCy also happens to have a Malayalam tokenizer which helped alot
It proved challenging to find large amounts of training data due to the low amount of data on Dravidian languages, I ended up choosing a tagged Malayalam dataset from http://hdl.handle.net/11234/1-1662 from the Delta Corpus, this dataset was tagged using a multilingual unsupervised tagger so I am skeptical about its real world accuracy, but I will take it to be ground truth for the sake of the assignment,

I run preprocessing.py to convert the "word no. - Token - Tag" text to spaCy train and test files
I split the data using a randomized 85/15 Split before converting to .spaCy files, 

Training Set : ~645k Tokens
Eval Set     : 114k Tokens

## Assignment Specific Training Details
I did my training in 5000 steps and 3 epochs
I set the training mode to CPU by default in the config file since my PC's gpu is broken and I don't want to get into dealing with CUDA on the rotunda PCs so training may take a while, for the sake of not having much time I run the training with half the steps on rotunda for testing
After training the model i get an accuracy of 95.17 on my best model on evaluation
from my observation this does not look like overfitting and should reflect the true accuracy (assuming the training data was accurately tagged, which doesn't look like the case)

#### Known Issues:
Numbers with commas are detected as nouns
The dataset tags some English and French text too for some reason instead of having something like a "Not Malayalam" Tag, I think this is a consequence of it being tagged by a multilingual tagger
