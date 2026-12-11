class WordDictionary:

    def __init__(self):
        self.children = {}
        self.end = False

    def addWord(self, word: str) -> None:
        node = self

        for c in word:
            if c not in node.children:
                node.children[c] = WordDictionary()
            node = node.children[c]
        
        node.end = True

    def search(self, word: str) -> bool:
        node = self
        if not word:
            if self.end: return True
            else: return False
        if word[0] != "." and word[0] not in self.children: return False

        if word[0] != ".": 
            return self.children[word[0]].search(word[1:])
        else:
            for key in self.children:
                if self.children[key].search(word[1:]): return True
            return False

