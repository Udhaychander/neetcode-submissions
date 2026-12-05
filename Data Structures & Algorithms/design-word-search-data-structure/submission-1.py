class WordDictionary:
    def __init__(self):
        self.store = {}
    def addWord(self, word: str) -> None:
        cur = self.store
        for c in word:
            if c not in cur:
                cur[c] = {}
            cur = cur[c]
        cur['#'] = True
    def search(self, word: str) -> bool:
        def dfs(node, i):
            if i == len(word):
                return '#' in node
            c = word[i]
            if c == '.':
                for key in node:
                    if key != '#' and dfs(node[key], i + 1):
                        return True
                return False
            if c not in node:
                return False
            return dfs(node[c], i + 1)
        return dfs(self.store, 0)