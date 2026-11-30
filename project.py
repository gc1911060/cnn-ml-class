from sklearn.model_selection import train_test_split 
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.utils import resample

from datasets import load_dataset
from pathlib import Path

import os

RANDOM_STATE = 7
PORTRAITS_GENRE = 6

def split(data, train_prop, test_prop):
    val_prop = 1 - train_prop - test_prop
    if(val_prop < 0): raise ValueError("Proportions' sum cannot be greater than 1.")


    x_temp, x_test, y_temp, y_test = train_test_split(data, test_size = test_prop)
    x_train, x_val, y_train, y_val = train_test_split(x_temp, y_temp, test_size = val_prop / test_prop, random_state = RANDOM_STATE)

    
def getData():
    dataset = load_dataset("huggan/wikiart",split="train")
    portraits = dataset.filter(lambda x: x["genre"]["class_label"] == PORTRAITS_GENRE)

    for i, painting in enumerate(portraits.take(100)):
        image = painting["image"]
        print(i, image.size)
        if i == 9:
            break;


def main():
    getData();
    #train, test, validation = split(d, train_prop=0.8, test_prop=0.1)

if __name__ == "__main__":
    main()