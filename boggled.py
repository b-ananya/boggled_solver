from typing import List, Tuple, Set

class TrieNode:
    def __init__(self, letter=None) -> None:
        self.letter = letter
        # add attributes for whether it is the end of a word and a collection of pointers to
        # next letters
        self.word_end :bool = False
        self.next_nodes :List[TrieNode] = []

class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()
        pass

    def generate_tree_from_file(self, suffix=None)->None:

        words = self._load_words()
        #add code here to set up the TrieNode tree structure for the words

        cur_node = self.root
        #loop through all words
        #words = ["ran", "ban", "can", "bookend"]
        for word in words:
            if suffix == None or word[len(word) - len(suffix):len(word)] == suffix:
                #loop through letters in word backwards
                i = len(word) - 1
                while i >= 0:
                    letter = word[i]

                    #check if letter found in next pointers
                    found = False
                    for node in cur_node.next_nodes:
                        if letter == node.letter:
                            cur_node = node
                            found = True
                            break
                    
                    #not found, create node
                    if not found:
                        new_node = TrieNode(letter)
                        cur_node.next_nodes.append(new_node)
                        cur_node = new_node
                    
                    #if the last letter, set to end
                    if i == 0:
                        cur_node.word_end = True
                    
                    #next letter
                    i-= 1

                cur_node = self.root        

                    
    # helper to load words. No modifications needed
    def _load_words(self):
        words = []
        with open("words.txt", "r", encoding="utf-8") as file:
            for line in file:
                word = line.strip()
                words.append(word)
        return words

# Implement the Boggled Solver. This Boggle has the following special properties:
# 1) All words returned should end in a specified suffix (i.e. encode the trie in reverse)
# 2) Board tiles may have more than 1 letter (e.g. "qu" or "an")
# 3) The number of times you can use the same tile in a word is variable
# Your implementation should account for all these properties.
class Boggled:

    # setup test initializes the game with the game board and the max number of times we can use each 
    # tile per word
    def setup_board(self, max_uses_per_tile: int, board:List[List[str]])->None:
        self.board = board
        self.trie = Trie()
        self.max = max_uses_per_tile
        self.uses = [[0]*len(board) for i in range(len(board[0]))]
        self.words = set()
        self.suffix = None
        pass

    
    # Returns a set of all words on the Boggle board that end in the suffix parameter string. Words can be found
    # in all 8 directions from a position on the board
    def get_all_words(self, suffix:str)->Set:
        self.suffix = suffix
        self.trie.generate_tree_from_file(suffix)
        for r in range(len(self.board)):
            for c in range(len(self.board[r])):
                if self.board[r][c] == suffix[-1]:
                    self.uses[r][c] += 1
                    node = self.check_tile(self.trie.root, suffix[-1])
                    self.get_all_words_recursive(r, c, node, self.board[r][c])
                    self.uses[r][c] -= 1
        return self.words
        pass


    # recursive helper for get_all_words. Customize parameters as needed; you will likely need params for 
    # at least a board position and tile
    def get_all_words_recursive(self, r, c, cur_node, word):

        if cur_node != None and cur_node.word_end == True and len(word) > len(self.suffix) and reversed(word) not in self.words:
            self.words.add("".join(reversed(word)))
       

        positions = [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)]

        for r_change, c_change in positions:

            row, col = r + r_change, c + c_change

            if self.is_valid_pos(row, col) and self.uses[row][col] < self.max and cur_node != None and self.check_tile(cur_node, self.board[row][col]) != None:
                #choose
                letter = self.board[row][col]
                self.uses[row][col] += 1
                next_node = self.check_tile(cur_node, str(letter))

                #explore
                self.get_all_words_recursive(row, col, next_node, word+ (letter[::-1]))

                #unchoose
                self.uses[row][col] -= 1



    def is_valid_pos(self, row, col):
        return 0 <= row < len(self.board) and 0 <= col < len(self.board[0])


    def check_next_letter(self, node: TrieNode, letter):
        if node.next_nodes == None:
            return None
        for n in node.next_nodes:
            if n.letter == letter:
                return n
        return None

    
    def check_tile(self, node: TrieNode, letters):

        if len(letters) == 1:
            return self.check_next_letter(node, letters)

        if node.next_nodes == None:
            return None

        for letter in reversed(letters):
            found = False
            if node.next_nodes == None:
                return None

            for n in node.next_nodes:
                if n.letter == letter:
                    node = n
                    found = True
                    break
            
            if found == False:
                return None

        if found == False:
            return None

        return node
