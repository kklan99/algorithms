# Trie (Prefix Tree) implementation in Python.
# A trie is an efficient tree-like data structure for storing and searching
# strings. It provides O(m) lookup, insertion, and deletion where m is the
# length of the key, and O(p) prefix search where p is the prefix length.

class TrieNode(object):
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie(object):
    """
    Trie (Prefix Tree) supporting insert, search, prefix lookup,
    deletion, and enumeration of all stored words.
    """
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        """Insert a word into the trie."""
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word):
        """Return True if the exact word exists in the trie."""
        node = self._find_node(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        """Return True if any word in the trie starts with the given prefix."""
        return self._find_node(prefix) is not None

    def delete(self, word):
        """
        Remove a word from the trie. Prunes branches that are no longer
        needed by any other word.
        """
        self._delete(self.root, word, 0)

    def words_with_prefix(self, prefix):
        """Return a sorted list of all words that start with the given prefix."""
        node = self._find_node(prefix)
        if node is None:
            return []
        results = []
        self._collect(node, list(prefix), results)
        return sorted(results)

    def _find_node(self, prefix):
        """Traverse the trie following prefix characters, return the end node or None."""
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def _collect(self, node, path, results):
        """DFS helper that gathers all complete words below node."""
        if node.is_end:
            results.append(''.join(path))
        for ch in node.children:
            path.append(ch)
            self._collect(node.children[ch], path, results)
            path.pop()

    def _delete(self, node, word, depth):
        """
        Recursively delete word. Returns True when the parent should
        remove its reference to this node.
        """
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


def test():
    t = Trie()

    # Insert and search
    t.insert("apple")
    t.insert("app")
    t.insert("application")
    t.insert("bat")
    t.insert("ball")

    assert t.search("apple") == True
    assert t.search("app") == True
    assert t.search("ap") == False
    assert t.search("bat") == True
    assert t.search("batman") == False

    # Prefix checks
    assert t.starts_with("app") == True
    assert t.starts_with("ba") == True
    assert t.starts_with("cat") == False

    # Words with prefix
    assert t.words_with_prefix("app") == ["app", "apple", "application"]
    assert t.words_with_prefix("ba") == ["ball", "bat"]
    assert t.words_with_prefix("z") == []

    # Delete
    t.delete("app")
    assert t.search("app") == False
    assert t.search("apple") == True
    assert t.starts_with("app") == True

    t.delete("apple")
    assert t.search("apple") == False
    assert t.search("application") == True

    # Delete non-existent word is a no-op
    t.delete("xyz")
    assert t.search("bat") == True

    print("All tests pass!")


if __name__ == '__main__':
    test()
