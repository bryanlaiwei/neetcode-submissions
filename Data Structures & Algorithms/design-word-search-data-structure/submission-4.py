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
        def dfs(node, l):
            if l >= len(word): return node.end
            if word[l] != "." and word[l] not in node.children: return False

            if word[l] != ".": 
                return dfs(node.children[word[l]], l + 1)
            else:
                for child in node.children.values():
                    if dfs(child, l + 1): return True
                return False
        
        return dfs(self, 0)

