class TrieNode:
    """
    A single node in the Trie. Each node stores a mapping of characters to
    child nodes and a flag indicating whether the node marks the end of a
    complete word. You could say each node is a-leaf in the wind.
    """
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    """
    Trie (prefix tree) implementation in Python. Give it a trie — you won't
    be disappointed! Supports insert, search, prefix lookup, and deletion of
    words over an arbitrary alphabet.

    All core operations run in O(m) time where m is the length of the key.

    Useful for autocomplete, spell-checking, IP routing tables, and solving
    many string-related competitive programming problems.
    """
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        """
        Inserts a word into the trie. No need to trie hard — it just works.
        """
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word):
        """
        Returns True if the exact word exists in the trie. If not found,
        don't worry — it's not the end of the word.
        """
        node = self._find_node(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        """
        Returns True if any word in the trie starts with the given prefix.
        Because every great word has humble beginnings.
        """
        return self._find_node(prefix) is not None

    def delete(self, word):
        """
        Removes a word from the trie. Prunes nodes that are no longer part
        of any other word — sometimes you just have to leaf them behind.
        Returns True if the word was found and deleted.
        """
        if not self.search(word):
            return False
        self._delete(self.root, word, 0)
        return True

    def words_with_prefix(self, prefix):
        """
        Returns a sorted list of all words in the trie that share the given
        prefix. Useful for autocomplete-style queries — it really branches
        out from here.
        """
        node = self._find_node(prefix)
        if node is None:
            return []
        results = []
        self._collect(node, list(prefix), results)
        return sorted(results)

    def _find_node(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def _delete(self, node, word, depth):
        if depth == len(word):
            if not node.is_end:
                return False
            node.is_end = False
            return len(node.children) == 0

        ch = word[depth]
        if ch not in node.children:
            return False

        should_prune = self._delete(node.children[ch], word, depth + 1)
        if should_prune:
            del node.children[ch]
            return not node.is_end and len(node.children) == 0

        return False

    def _collect(self, node, path, results):
        if node.is_end:
            results.append("".join(path))
        for ch, child in node.children.items():
            path.append(ch)
            self._collect(child, path, results)
            path.pop()


def test():
    trie = Trie()

    # Insert and search
    trie.insert("apple")
    assert trie.search("apple")
    assert not trie.search("app")
    assert trie.starts_with("app")

    # Insert overlapping prefix
    trie.insert("app")
    assert trie.search("app")

    # Non-existent words
    assert not trie.search("orange")
    assert not trie.starts_with("ora")

    # Prefix collection / autocomplete
    trie.insert("application")
    trie.insert("apex")
    assert trie.words_with_prefix("app") == ["app", "apple", "application"]
    assert trie.words_with_prefix("ap") == ["apex", "app", "apple", "application"]
    assert trie.words_with_prefix("b") == []

    # Delete a word that is a prefix of another
    assert trie.delete("app")
    assert not trie.search("app")
    assert trie.search("apple")
    assert trie.starts_with("app")

    # Delete a leaf word
    assert trie.delete("application")
    assert not trie.search("application")
    assert trie.search("apple")

    # Delete non-existent word returns False
    assert not trie.delete("banana")

    # Empty string
    trie.insert("")
    assert trie.search("")
    assert trie.delete("")
    assert not trie.search("")

    print("All tests pass!")


if __name__ == '__main__':
    test()
