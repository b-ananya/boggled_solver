from unittest import TestCase
from boggled import Boggled
from boggled import Trie

class BoggledStudentTests(TestCase):
    def setUp(self) -> None:
        return super().setUp()

    def test_trie(self):
        # write tests to make sure your trie is set up correctly (try finding real words and
        # make sure you can't find words that aren't real words)
        tree = Trie()
        tree.generate_tree_from_file("end")
        
        word = "dnekoob"
        cur_node = tree.root
        for letter in word:
            found = False
            for node in cur_node.next_nodes:
                if letter == node.letter:
                    found = True
                    cur_node = node
                    break
            self.assertTrue(found)


        new_tree = Trie()
        new_tree.generate_tree_from_file("an")

        word = "deoottnat"
        cur_node = tree.root
        for letter in word:
            found = False
            for node in cur_node.next_nodes:
                if letter == node.letter:
                    found = True
                    cur_node = node
                    break
                
        self.assertFalse(found)




    def test_simple_board(self):
        board = [["z", "r", "a", "n"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"]]

        # add code here to test this simple board with "an" as the suffix.
        # Your solver should find the word "ran"
        game = Boggled()
        game.setup_board(1, board)
        words = game.get_all_words("an")
        self.assertTrue("ran" in words)
        

    def test_other_tests(self):
        # write whatever test cases you feel will help!  Here are a few suggestions for interesting cases:
        # -Multi-letter tiles on the board
        # -Multi-letter tiles that are also part of the suffix (e.g. a tile "in" where the suffix is "ing")
        # -Tile reuse (no multi-letter tiles) - a case for no tile reuse, and a case for tile reuse greater than 
        #           1 with single letters
        # -Tile reuse (with multi-letter tiles) - same case as above, but with multi-letter tiles!
        # -Big Board - a board that is larger than 4x4
        
        
        #test "ran" with "ra"
        board = [["z", "r", "ra", "n"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"]]

        game = Boggled()
        game.setup_board(1, board)
        words = game.get_all_words("an")
        self.assertTrue("ran" in words)


        #test "in" in "-ing"
        board = [["z", "r", "in", "g"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"]]

        game = Boggled()
        game.setup_board(2, board)
        words = game.get_all_words("ing")
        self.assertTrue("ring" in words)


        #test tile reuse
        board = [["b", "ri", "n", "g"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"]]

        game = Boggled()
        game.setup_board(2, board)
        words = game.get_all_words("ing")
        self.assertTrue("bring" in words)


        #test large board
        board = [["z", "r", "in", "g", "z"],
                 ["z", "z", "z", "z", "z"],
                 ["z", "z", "z", "z", "z"],
                 ["z", "z", "z", "z", "z"],
                 ["z", "z", "z", "z", "z"]]

        game = Boggled()
        game.setup_board(2, board)
        words = game.get_all_words("ing")
        self.assertTrue("ringing" in words)


        #test large board
        board = [["z", "r", "i", "g", "z", "z"],
                 ["z", "z", "n", "e", "z", "z"],
                 ["z", "z", "z", "d", "z", "z"],
                 ["z", "d", "z", "z", "z", "z"],
                 ["z", "e", "z", "z", "z", "z"],
                 ["z", "z", "z", "d", "e", "z"]]

        game = Boggled()
        game.setup_board(2, board)
        words = game.get_all_words("ing")
        self.assertTrue("ringing" in words)
        self.assertTrue("ring" in words)
        self.assertTrue("zing" in words)