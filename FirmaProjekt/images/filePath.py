import os

def getFilePath():
    dirpath = os.path.dirname(__file__)
    filepath = os.path.join(dirpath, 'neuronalNetwork.png')
    return filepath